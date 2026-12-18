# Unit 4 - Question 4.2: CSV to JSON, XML and HTML
import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean
from collections import defaultdict

rows = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 88, "Pass"],
    [2, "Riya", "IT", 92, "Pass"],
    [3, "Karan", "CSE", 67, "Pass"],
    [4, "Neha", "ECE", 74, "Pass"],
    [5, "Rohit", "IT", 55, "Pass"],
    [6, "Pooja", "CSE", 95, "Pass"],
    [7, "Arjun", "ECE", 42, "Pass"],
    [8, "Simran", "IT", 81, "Pass"],
    [9, "Vikas", "CSE", 35, "Pass"],
    [10, "Meena", "ECE", 90, "Pass"]
]

with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

with open("students.csv", "r") as f:
    data = list(csv.DictReader(f))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [r["Score"] for r in data]
print("Count:", len(data), "Mean:", mean(scores),
      "Minimum:", min(scores), "Maximum:", max(scores))

groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])
for branch, values in groups.items():
    print(branch, "count:", len(values), "average:", round(mean(values), 2))

limit = float(input("Enter minimum score to include: "))
filtered = [r for r in data if r["Score"] >= limit]

with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html = "<html><body><h2>Student Report</h2><table border='1'>"
html += "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"
for r in filtered:
    html += "<tr>" + "".join("<td>" + str(r[k]) + "</td>"
                              for k in ["ID", "Name", "Branch", "Score", "Status"]) + "</tr>"
html += "</table></body></html>"
with open("students.html", "w") as f:
    f.write(html)

print("Exported", len(filtered), "records to JSON, XML and HTML.")
