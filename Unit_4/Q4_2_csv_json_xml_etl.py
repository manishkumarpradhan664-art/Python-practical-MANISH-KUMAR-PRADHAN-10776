# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 4 | Question: 4.2
"""Structured Data ETL Pipeline: CSV to JSON, XML and HTML."""

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from html import escape

csv_file = Path("students.csv")
records = [
    {"ID": 1, "Name": "Asha", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Ravi", "Branch": "ECE", "Score": 72, "Status": "Pass"},
    {"ID": 3, "Name": "Neha", "Branch": "CSE", "Score": 91, "Status": "Pass"},
    {"ID": 4, "Name": "Aman", "Branch": "ME", "Score": 38, "Status": "Fail"},
    {"ID": 5, "Name": "Sara", "Branch": "ECE", "Score": 67, "Status": "Pass"},
    {"ID": 6, "Name": "Kabir", "Branch": "CSE", "Score": 54, "Status": "Pass"},
    {"ID": 7, "Name": "Ira", "Branch": "ME", "Score": 82, "Status": "Pass"},
    {"ID": 8, "Name": "Dev", "Branch": "ECE", "Score": 45, "Status": "Pass"},
    {"ID": 9, "Name": "Mira", "Branch": "CSE", "Score": 76, "Status": "Pass"},
    {"ID": 10, "Name": "Arjun", "Branch": "ME", "Score": 60, "Status": "Pass"},
]
if not csv_file.exists():
    with csv_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

with csv_file.open(newline="", encoding="utf-8") as f:
    data = list(csv.DictReader(f))
for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

threshold = 50
cleaned = [row for row in data if row["Score"] >= threshold]
scores_by_branch = defaultdict(list)
for row in data:
    scores_by_branch[row["Branch"]].append(row["Score"])

print("Summary by branch (mean, min, max, count):")
for branch, scores in sorted(scores_by_branch.items()):
    print(branch, round(statistics.mean(scores), 2), min(scores), max(scores), len(scores))

Path("cleaned_students.json").write_text(json.dumps(cleaned, indent=4), encoding="utf-8")

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write("cleaned_students.xml", encoding="utf-8", xml_declaration=True)

headers = list(cleaned[0].keys())
html_rows = "".join("<tr>" + "".join(f"<td>{escape(str(row[h]))}</td>" for h in headers) + "</tr>" for row in cleaned)
html = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{{font-family:Arial;margin:30px}} table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #999;padding:9px;text-align:left}} th{{background:#dce8f5}}
tr:nth-child(even){{background:#f4f7fa}}</style></head>
<body><h1>Cleaned Student Report</h1><p>Threshold: Score >= {threshold}</p>
<table><tr>{''.join(f'<th>{escape(h)}</th>' for h in headers)}</tr>{html_rows}</table></body></html>"""
Path("student_report.html").write_text(html, encoding="utf-8")
print(f"Filtered {len(cleaned)} of {len(data)} records. JSON, XML and HTML reports saved.")
