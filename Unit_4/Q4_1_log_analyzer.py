# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 4 | Question: 4.1
"""Multi-File Log Analyzer & Report Generator."""

from collections import Counter
from datetime import datetime
from pathlib import Path

log_path = Path("server.log")
report_path = Path("report.txt")
audit_path = Path("audit.txt")

if not log_path.exists():
    severities = ["INFO", "WARNING", "ERROR"]
    with log_path.open("w", encoding="utf-8") as file:
        for i in range(1, 26):
            level = severities[i % len(severities)]
            file.write(f"2026-12-{(i % 28) + 1:02d} 10:{i % 60:02d}:00 {level} Server request {i} processed successfully\n")

with log_path.open("r", encoding="utf-8") as file:
    lines = file.readlines()

word_counter = Counter()
severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
for line in lines:
    word_counter.update(word.lower().strip(".,:;!?[]()") for word in line.split())
    for level in severity_counts:
        if f" {level} " in line:
            severity_counts[level] += 1

total_words = sum(len(line.split()) for line in lines)
total_chars = sum(len(line) for line in lines)
report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_chars}",
    "Severity counts:",
]
report.extend(f"  {level}: {count}" for level, count in severity_counts.items())
report.append("Top 5 frequent words:")
report.extend(f"  {word}: {count}" for word, count in word_counter.most_common(5))
report_path.write_text("\n".join(report) + "\n", encoding="utf-8")

with audit_path.open("a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print(f"\nSaved {report_path} and appended timestamp to {audit_path}.")
