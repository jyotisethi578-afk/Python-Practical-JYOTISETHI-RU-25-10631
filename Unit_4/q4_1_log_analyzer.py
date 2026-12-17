# Name: JYOTI SETHI | Roll No: RU-25-10631 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import random
import re
from collections import Counter
from datetime import datetime, timedelta

random.seed(7)
levels = ["INFO", "WARNING", "ERROR"]
messages = {
    "INFO": ["User login successful", "Server started on port 8080", "Backup completed successfully",
             "Request processed in 120ms"],
    "WARNING": ["Disk usage above 80 percent", "Slow response from database", "Memory usage is high"],
    "ERROR": ["Database connection failed", "File not found", "Timeout while processing request"],
}

# --- Write mode: generate server.log (25 lines) ---
start = datetime(2026, 12, 1, 9, 0, 0)
with open("server.log", "w") as f:
    for i in range(25):
        lvl = random.choices(levels, weights=[5, 3, 2])[0]
        ts = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {lvl} {random.choice(messages[lvl])}\n")

# --- Read mode: analyze ---
with open("server.log", "r") as f:
    lines = f.readlines()

total_lines = len(lines)
total_words = sum(len(l.split()) for l in lines)
total_chars = sum(len(l) for l in lines)
severity = Counter(l.split()[2] for l in lines)

# word frequency on message text only (skip timestamp and level)
words = []
for l in lines:
    words += re.findall(r"[a-z]+", " ".join(l.split()[3:]).lower())
top5 = Counter(words).most_common(5)

# --- Write mode: report.txt ---
with open("report.txt", "w") as r:
    r.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
    r.write(f"Total lines     : {total_lines}\nTotal words     : {total_words}\n"
            f"Total characters: {total_chars}\n\nSeverity counts:\n")
    for lvl in levels:
        r.write(f"  {lvl:<8}: {severity[lvl]}\n")
    r.write("\nTop 5 frequent words:\n")
    for w, c in top5:
        r.write(f"  {w:<12}: {c}\n")

# --- Append mode: audit.txt ---
with open("audit.txt", "a") as a:
    a.write(f"Report generated at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

with open("report.txt") as r:
    print(r.read())
print("Files created: server.log, report.txt, audit.txt")
