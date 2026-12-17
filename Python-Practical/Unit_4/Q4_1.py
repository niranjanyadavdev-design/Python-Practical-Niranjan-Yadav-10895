# Name: Niranjan Yadav
# Roll No: RU-25-10895
# Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter

log_file = "server.log"
report_file = "report.txt"
audit_file = "audit.txt"

sample_logs = [
    "2026-12-17 09:00:00 INFO Server started successfully",
    "2026-12-17 09:01:00 INFO User login successful",
    "2026-12-17 09:02:00 WARNING Disk space is getting low",
    "2026-12-17 09:03:00 ERROR Database connection failed",
    "2026-12-17 09:04:00 INFO Request processed",
    "2026-12-17 09:05:00 INFO User logout successful",
    "2026-12-17 09:06:00 WARNING High memory usage detected",
    "2026-12-17 09:07:00 ERROR File not found",
    "2026-12-17 09:08:00 INFO Backup completed",
    "2026-12-17 09:09:00 INFO Request processed",
    "2026-12-17 09:10:00 WARNING Response time is high",
    "2026-12-17 09:11:00 ERROR Network connection lost",
    "2026-12-17 09:12:00 INFO Server health check passed",
    "2026-12-17 09:13:00 INFO Request processed",
    "2026-12-17 09:14:00 WARNING CPU usage is high",
    "2026-12-17 09:15:00 ERROR Authentication failed",
    "2026-12-17 09:16:00 INFO User login successful",
    "2026-12-17 09:17:00 INFO Cache cleared",
    "2026-12-17 09:18:00 ERROR Service unavailable",
    "2026-12-17 09:19:00 INFO Server stopped safely"
]

with open(log_file, "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()
for line in lines:
    parts = line.split()
    if len(parts) >= 3 and parts[2] in severity:
        severity[parts[2]] += 1
    word_counter.update(word.lower().strip(".,:!?") for word in parts[3:])

total_words = sum(len(line.split()) for line in lines)
total_characters = sum(len(line) for line in lines)
top_words = word_counter.most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_characters}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    "Top 5 frequent message words:"
]
report.extend(f"{word}: {count}" for word, count in top_words)

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open(audit_file, "a", encoding="utf-8") as file:
    file.write("Executed at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print("\n".join(report))
print(f"\nFiles created: {log_file}, {report_file}, {audit_file}")
