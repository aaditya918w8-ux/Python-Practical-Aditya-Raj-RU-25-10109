# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

THRESHOLD = 60

ROWS = [
    ("S01", "Aarav", "CSE", 78, "Pass"), ("S02", "Diya", "ECE", 55, "Fail"),
    ("S03", "Kabir", "CSE", 91, "Pass"), ("S04", "Meera", "ME", 67, "Pass"),
    ("S05", "Rohan", "ECE", 45, "Fail"), ("S06", "Sana", "ME", 82, "Pass"),
    ("S07", "Vikram", "CSE", 59, "Fail"), ("S08", "Isha", "ECE", 73, "Pass"),
    ("S09", "Arjun", "ME", 88, "Pass"), ("S10", "Tara", "CSE", 64, "Pass"),
    ("S11", "Nikhil", "ECE", 70, "Pass"), ("S12", "Pooja", "ME", 52, "Fail"),
]


def write_sample_csv(path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(ROWS)


def read_csv(path):
    with open(path, newline="") as f:
        records = list(csv.DictReader(f))
    for r in records:
        r["Score"] = int(r["Score"])
    return records


def statistics(records):
    scores = [r["Score"] for r in records]
    print(f"Records: {len(records)} | Mean: {sum(scores)/len(scores):.2f} "
          f"| Min: {min(scores)} | Max: {max(scores)}")
    groups = defaultdict(list)
    for r in records:
        groups[r["Branch"]].append(r["Score"])
    print("Per branch:")
    for b, s in sorted(groups.items()):
        print(f"  {b:<4} count={len(s)} mean={sum(s)/len(s):.2f} min={min(s)} max={max(s)}")
    return groups


def export_json(records, path):
    with open(path, "w") as f:
        json.dump(records, f, indent=4)


def export_xml(records, path):
    root = ET.Element("students")
    for r in records:
        st = ET.SubElement(root, "student", id=r["ID"])
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(st, key.lower()).text = str(r[key])
    ET.indent(ET.ElementTree(root))
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def export_html(records, path):
    head = ["ID", "Name", "Branch", "Score", "Status"]
    html = ["<html><head><title>Student Report</title><style>",
            "body{font-family:Arial;margin:30px}",
            "table{border-collapse:collapse;width:70%}",
            "th{background:#2c3e50;color:#fff;padding:8px}",
            "td{border:1px solid #ccc;padding:8px;text-align:center}",
            "tr:nth-child(even){background:#f2f2f2}",
            "</style></head><body>",
            f"<h2>Students scoring {THRESHOLD}+ marks</h2><table><tr>"]
    html += [f"<th>{h}</th>" for h in head] + ["</tr>"]
    for r in records:
        html.append("<tr>" + "".join(f"<td>{r[h]}</td>" for h in head) + "</tr>")
    html.append("</table></body></html>")
    with open(path, "w") as f:
        f.write("\n".join(html))


def main():
    write_sample_csv("students.csv")
    records = read_csv("students.csv")
    statistics(records)
    filtered = [r for r in records if r["Score"] >= THRESHOLD]
    print(f"\nRecords with Score >= {THRESHOLD}: {len(filtered)}")
    export_json(filtered, "students.json")
    export_xml(filtered, "students.xml")
    export_html(filtered, "students.html")
    print("Exported: students.json, students.xml, students.html")


if __name__ == "__main__":
    main()
