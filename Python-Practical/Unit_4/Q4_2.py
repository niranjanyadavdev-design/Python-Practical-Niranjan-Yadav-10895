# Name: Niranjan Yadav
# Roll No: RU-25-10895
# Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV to JSON, XML and HTML)

import csv
import json
import xml.etree.ElementTree as ET
from html import escape
from statistics import mean

csv_file = "students.csv"
records = [
    {"ID": 1, "Name": "Aarav", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Diya", "Branch": "IT", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Kabir", "Branch": "CSE", "Score": 91, "Status": "Pass"},
    {"ID": 4, "Name": "Meera", "Branch": "ECE", "Score": 65, "Status": "Pass"},
    {"ID": 5, "Name": "Ishaan", "Branch": "IT", "Score": 42, "Status": "Pass"},
    {"ID": 6, "Name": "Anaya", "Branch": "CSE", "Score": 35, "Status": "Fail"},
    {"ID": 7, "Name": "Rohan", "Branch": "ECE", "Score": 81, "Status": "Pass"},
    {"ID": 8, "Name": "Sara", "Branch": "IT", "Score": 94, "Status": "Pass"},
    {"ID": 9, "Name": "Vivaan", "Branch": "CSE", "Score": 58, "Status": "Pass"},
    {"ID": 10, "Name": "Tara", "Branch": "ECE", "Score": 73, "Status": "Pass"}
]

with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

with open(csv_file, "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [row["Score"] for row in data]
groups = {}
for row in data:
    groups.setdefault(row["Branch"], []).append(row["Score"])

print("Overall count:", len(data))
print("Mean:", round(mean(scores), 2), "Min:", min(scores), "Max:", max(scores))
print("\nBranch-wise statistics:")
for branch, values in groups.items():
    print(branch, "Mean:", round(mean(values), 2),
          "Min:", min(values), "Max:", max(values), "Count:", len(values))

threshold = float(input("\nEnter minimum score threshold (default 50): ") or 50)
filtered = [row for row in data if row["Score"] >= threshold]

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(filtered, file, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in filtered
)
headers = "".join(f"<th>{escape(key)}</th>" for key in filtered[0].keys()) if filtered else ""
html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Student Report</title>
<style>body{{font-family:Arial;margin:30px}} table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #999;padding:9px;text-align:left}} th{{background:#dce8f5}}</style>
</head><body><h1>Filtered Student Report</h1>
<table><tr>{headers}</tr>{html_rows}</table></body></html>"""
with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print(f"\nExported {len(filtered)} records to students.json, students.xml and students.html")
