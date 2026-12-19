# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 4
# Question: 4.2

"""Structured Data ETL Pipeline: CSV -> JSON, XML, HTML"""
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

CSV_FILE = "students.csv"
THRESHOLD = 60

RECORDS = [
    (1, "Aarav",  "CSE",   78, "Pass"), (2, "Diya",   "CSE",   92, "Pass"),
    (3, "Kabir",  "ECE",   55, "Pass"), (4, "Meera",  "ECE",   38, "Fail"),
    (5, "Rohan",  "MECH",  67, "Pass"), (6, "Sneha",  "MECH",  81, "Pass"),
    (7, "Vikram", "CSE",   45, "Pass"), (8, "Anita",  "CIVIL", 73, "Pass"),
    (9, "Tarun",  "CIVIL", 29, "Fail"), (10, "Isha",  "ECE",   88, "Pass"),
    (11, "Jay",   "CSE",   64, "Pass"), (12, "Kiran", "MECH",  59, "Pass"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(RECORDS)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
    return rows


def statistics(rows):
    scores = [r["Score"] for r in rows]
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    return {
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores), "max": max(scores), "count": len(scores),
        "per_branch": {b: {"count": len(s), "avg": round(sum(s) / len(s), 2)}
                       for b, s in groups.items()},
    }


def export_json(rows, stats):
    with open("output.json", "w") as f:
        json.dump({"statistics": stats, "records": rows}, f, indent=4)


def export_xml(rows):
    root = ET.Element("students")
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write("output.xml", encoding="utf-8", xml_declaration=True)


def export_html(rows, stats):
    css = ("body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}"
           "th{background:#2c3e50;color:#fff}th,td{border:1px solid #ccc;padding:8px;text-align:center}"
           "tr:nth-child(even){background:#f2f2f2}")
    body = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>" for r in rows)
    html = (f"<html><head><title>Report</title><style>{css}</style></head><body>"
            f"<h2>Students with Score &gt;= {THRESHOLD}</h2>"
            f"<p>Mean: {stats['mean']} | Min: {stats['min']} | Max: {stats['max']} | "
            f"Count: {stats['count']}</p>"
            "<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"
            f"{body}</table></body></html>")
    with open("report.html", "w") as f:
        f.write(html)


def main():
    create_csv()
    rows = read_csv()
    stats = statistics(rows)
    print("Overall statistics:", {k: v for k, v in stats.items() if k != "per_branch"})
    for branch, s in stats["per_branch"].items():
        print(f"  {branch:<6} count={s['count']} avg={s['avg']}")
    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\n{len(filtered)} of {len(rows)} records have Score >= {THRESHOLD}")
    export_json(filtered, stats)
    export_xml(filtered)
    export_html(filtered, stats)
    print("Created: students.csv, output.json, output.xml, report.html")


if __name__ == "__main__":
    main()
