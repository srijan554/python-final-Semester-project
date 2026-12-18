# Unit 4 - Question 4.1: Log File Analyzer
from datetime import datetime
from collections import Counter

logs = [
    "2026-12-01 09:00:00 INFO Server started",
    "2026-12-01 09:05:00 INFO User login",
    "2026-12-01 09:10:00 WARNING Memory is high",
    "2026-12-01 09:15:00 ERROR Database failed",
    "2026-12-01 09:20:00 INFO User logout",
    "2026-12-01 09:25:00 INFO Backup completed",
    "2026-12-01 09:30:00 WARNING Disk space low",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Server running",
    "2026-12-01 09:45:00 INFO User login",
    "2026-12-01 09:50:00 WARNING Network slow",
    "2026-12-01 09:55:00 ERROR Request failed",
    "2026-12-01 10:00:00 INFO Backup completed",
    "2026-12-01 10:05:00 INFO User registered",
    "2026-12-01 10:10:00 WARNING CPU is high",
    "2026-12-01 10:15:00 ERROR Database failed",
    "2026-12-01 10:20:00 INFO Server running",
    "2026-12-01 10:25:00 INFO User logout",
    "2026-12-01 10:30:00 WARNING Disk space low",
    "2026-12-01 10:35:00 INFO Server stopped"
]

with open("server.log", "w") as f:
    f.write("\\n".join(logs))

with open("server.log", "r") as f:
    lines = f.readlines()

counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
words = []
for line in lines:
    for level in counts:
        if level in line:
            counts[level] += 1
    words.extend(line.lower().split())

report = [
    "SERVER LOG REPORT",
    "Total lines: " + str(len(lines)),
    "Total words: " + str(len(words)),
    "Total characters: " + str(sum(len(line) for line in lines)),
    "Severity counts: " + str(counts),
    "Top 5 words: " + str(Counter(words).most_common(5))
]

with open("report.txt", "w") as f:
    f.write("\\n".join(report))
with open("audit.txt", "a") as f:
    f.write("Report created: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\\n")

print("\\n".join(report))
print("Created server.log, report.txt and audit.txt")
