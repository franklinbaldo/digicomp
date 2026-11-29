#!/usr/bin/env python3
"""Check documentary DR-70 manual fixtures; optionally compare a modern model."""
import argparse
import hashlib
import json
import math
from datetime import date, time
from pathlib import Path
from urllib.parse import urldefrag

from check_documentary_observations import load_json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "documentary-observations"
MANUAL = DATA / "dr70-manual-1978.json"
SIGNS = "Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces".split()
FAMILY = "DIGICOMP-MANUFACTURER-1978-MANUAL-LETTER"
LABEL = "MANUFACTURER_DOCUMENTARY_NOT_INSTRUMENTAL"
FORMAT = {
    "chart_header": (240, "XIX-07", ["C1", "NATAL", "TROP", "P.LONG", "PLAC"]),
    # H01 selector line precedes the H01 value row.
    "table_houses": (258, "XIX-25", ["H01"] + [f"H{i:02}" for i in range(1, 13)]),
    "table_scan": (259, "XIX-26", ["SCAN", "ORB", "10.01", "11.11"]),
    "print": (270, "XIX-37", ["PRINT"]),
    "list": (274, "XIX-41", ["LIST", "INTVL", "*"]),
}
HOUSE_FIELDS = {"H01", "H02", "H10"}
PLANETS = {"Sun", "Moon", "Uranus"}


def integer(n, low, high):
    return type(n) is int and low <= n <= high


def longitude(position):
    fields = position[1:]
    if (len(fields) not in (2, 3) or position[0] not in SIGNS
            or not integer(fields[0], 0, 29)
            or any(not integer(n, 0, 59) for n in fields[1:])):
        raise ValueError(f"invalid zodiac position: {position!r}")
    deg, minute, *sec = fields
    return SIGNS.index(position[0]) * 30 + deg + minute / 60 + (sec[0] if sec else 0) / 3600


def geographic(dms, *, latitude):
    degree, minute, second, hemisphere = dms
    limit = 90 if latitude else 180
    if (hemisphere not in (("N", "S") if latitude else ("E", "W"))
            or not integer(degree, 0, limit) or not integer(minute, 0, 59)
            or not integer(second, 0, 59) or degree == limit and (minute or second)):
        raise ValueError(f"invalid geographic coordinate: {dms!r}")
    return (-1 if hemisphere in ("S", "W") else 1) * (degree + minute / 60 + second / 3600)


def format_checks(printer, carlson):
    if set(printer) != set(FORMAT):
        raise ValueError("printer operation coverage changed")
    for group, (page, label, tokens) in FORMAT.items():
        if printer[group] != {"pdf_page": page, "printed_page": label, "tokens": tokens}:
            raise ValueError(f"manual printer example changed: {group}")
    manual_rows = printer["table_houses"]["tokens"][1:]
    other_rows = [row["house"] for row in carlson["readings"]]
    if manual_rows != other_rows:
        raise ValueError("manual and Carlson house identifiers diverge")
    return len(manual_rows)


def check_document(doc, carlson, golden):
    source = doc["source"]
    if (type(doc["format_version"]) is not int or doc["format_version"] != 1
            or source["id"] != "DR70-CASE-MANUAL-1978" or source["family"] != FAMILY
            or doc["classification"] != LABEL or doc["sample_split"] != "exploratory"
            or doc["native_print_authenticated"] is not False
            or carlson["source_family_id"] == FAMILY):
        raise ValueError("manual cannot be promoted or merged with Carlson lineage")
    if any(
        row.get("id") == source["id"] or row.get("source_family_id") == FAMILY
        or row.get("source", {}).get("catalog_ref") == "F19"
        or row.get("source", {}).get("sha256") == source["sha256"]
        or urldefrag(row.get("source", {}).get("url", ""))[0] == source["url"]
        for row in golden["observations"]
    ):
        raise ValueError("manual reference leaked into the instrumental corpus")
    if (source["url"] != "https://www.dvq.com/docs/manuals/dr70.pdf"
            or source["sha256"] != "ee03b5e0803e120d9e6c7fcc387180524ec684207a0259210ccf7b16b4ff3a90"
            or source["pages"] != 363 or source["bytes"] != 58_421_248):
        raise ValueError("original scan identity changed")
    case_ids = set()
    count = 0
    for case in doc["cases"]:
        if case["id"] in case_ids or case["zodiac"] != "tropical":
            raise ValueError("duplicate case or unsupported zodiac")
        case_ids.add(case["id"])
        date.fromisoformat(case["date"])
        clock = time.fromisoformat(case["gmt"])
        if clock.tzinfo is not None or clock.microsecond:
            raise ValueError("manual GMT must be supplied directly to the second")
        place = case["place"]
        if place:
            if place["houses"] != "Placidus":
                raise ValueError("only documented Placidus cases are supported")
            geographic(place["latitude_dms"], latitude=True)
            geographic(place["longitude_dms"], latitude=False)
        seen = set()
        for row in case["readings"]:
            field = row["field"]
            if field in seen or field not in PLANETS | HOUSE_FIELDS:
                raise ValueError(f"duplicate or unsupported field: {field}")
            seen.add(field)
            if field in HOUSE_FIELDS and not place:
                raise ValueError("house comparisons require latitude and longitude")
            if not integer(row["pdf_page"], 1, source["pages"]):
                raise ValueError("invalid physical PDF locator")
            longitude(row["position"])
            if len(row["position"]) != (4 if field == "Sun" else 3):
                raise ValueError(f"wrong source precision for {field}")
            if "motion" in row and (field != "Uranus" or row["motion"] != "retrograde"):
                raise ValueError("unexpected motion claim")
            count += 1
        if not seen:
            raise ValueError("empty manual case")
    progression_dates = set()
    for row in doc["sec_documentary_only"]:
        day = date.fromisoformat(row["date"])
        st = time.fromisoformat(row["sidereal_time"])
        if day in progression_dates or st.tzinfo is not None or st.microsecond or row["pdf_page"] != 144:
            raise ValueError("invalid SEC letter row")
        progression_dates.add(day)
        for field, length in (("asc", 3), ("sun", 4), ("moon", 3)):
            if len(row[field]) != length:
                raise ValueError("wrong SEC letter precision")
            longitude(row[field])
    return dict(cases=len(case_ids), angles=count, sec_rows=len(progression_dates),
                printer_operations=len(doc["printer"]), carlson_house_labels=format_checks(doc["printer"], carlson))


def verify_pdf(path, source):
    with path.open("rb") as handle:
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
    if path.stat().st_size != source["bytes"] or digest != source["sha256"]:
        raise ValueError("PDF does not match the recorded scan")
    return digest


def arcseconds(modern, historical):
    if not math.isfinite(modern):
        raise ValueError("non-finite modern reference")
    return ((modern - historical + 180) % 360 - 180) * 3600


def modern_comparisons(doc, swe):
    if swe.version != "2.10.03":
        raise ValueError("use the pinned Swiss Ephemeris 2.10.03 reference")
    results = []
    bodies = {"Sun": swe.SUN, "Moon": swe.MOON, "Uranus": swe.URANUS}
    for case in doc["cases"]:
        day = date.fromisoformat(case["date"])
        gmt = time.fromisoformat(case["gmt"])
        jd = swe.julday(day.year, day.month, day.day, gmt.hour + gmt.minute / 60 + gmt.second / 3600)
        place = case["place"]
        cusps = None
        if place:
            lat = geographic(place["latitude_dms"], latitude=True)
            lon = geographic(place["longitude_dms"], latitude=False)
            cusps, _ = swe.houses(jd, lat, lon, b"P")
        for row in case["readings"]:
            field = row["field"]
            speed = None
            if field in bodies:
                values, flags = swe.calc_ut(jd, bodies[field], swe.FLG_MOSEPH | swe.FLG_SPEED)
                if not flags & swe.FLG_MOSEPH or not flags & swe.FLG_SPEED:
                    raise ValueError("unexpected ephemeris or missing speed")
                modern, speed = values[0], values[3]
            else:
                modern = cusps[int(field[1:]) - 1]
            historical = longitude(row["position"])
            delta = arcseconds(modern, historical)
            resolution = 1 if len(row["position"]) == 4 else 60
            result = dict(case=case["id"], field=field, pdf_page=row["pdf_page"],
                          document_deg=round(historical, 8), modern_deg=round(modern, 8),
                          modern_minus_document_arcsec=round(delta, 4),
                          display_step_arcsec=resolution,
                          within_half_display_step=abs(delta) <= resolution / 2)
            if "motion" in row:
                if not math.isfinite(speed):
                    raise ValueError("non-finite planet speed")
                result["motion_agrees"] = speed < 0
            results.append(result)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, help="optional local copy of source scan; no download")
    parser.add_argument("--modern", action="store_true", help="optional Swiss Ephemeris/Moshier comparison")
    args = parser.parse_args()
    try:
        doc = load_json(MANUAL)
        summary = check_document(doc, load_json(DATA / "carlson-fig1-f83.json"),
                                 load_json(ROOT / "data" / "fidelity" / "observations.json"))
        report = dict(classification=LABEL, **summary, instrumental_fidelity="NOT_RUN_NO_GOLDEN",
                      sec_comparison="NOT_RUN_SEC_MODEL_UNVERIFIED")
        if args.pdf:
            report["verified_pdf_sha256"] = verify_pdf(args.pdf, doc["source"])
        if args.modern:
            try:
                import swisseph as swe
            except ImportError:
                parser.error("--modern requires pyswisseph==2.10.3.2")
            report["modern_reference"] = f"Swiss Ephemeris {swe.version}/Moshier; modern minus manual"
            report["comparisons"] = modern_comparisons(doc, swe)
    except (OSError, ValueError, KeyError, TypeError) as err:
        parser.error(str(err))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
