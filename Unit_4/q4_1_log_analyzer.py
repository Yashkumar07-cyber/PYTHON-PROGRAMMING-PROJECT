# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 4
# Question: 4.1

"""Multi-File Log Analyzer & Report Generator"""
import random
import re
from collections import Counter
from datetime import datetime, timedelta

LOG_FILE, REPORT_FILE, AUDIT_FILE = "server.log", "report.txt", "audit.txt"

MESSAGES = {
    "INFO": ["User login successful", "Request served in 120ms", "Cache refreshed",
             "Backup completed successfully", "Service started"],
    "WARNING": ["Disk usage above 80 percent", "Slow database query detected",
                "Memory usage high", "Retrying connection to server"],
    "ERROR": ["Database connection failed", "Request timeout on server",
              "File not found", "Authentication service unavailable"],
}


def generate_log(path, lines=25):
    random.seed(7)
    t = datetime(2026, 12, 1, 8, 0, 0)
    with open(path, "w") as f:                     # write mode
        for _ in range(lines):
            level = random.choices(list(MESSAGES), weights=[5, 3, 2])[0]
            t += timedelta(minutes=random.randint(1, 30))
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")


def analyze(path):
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(path, "r") as f:                      # read mode
        for line in f:
            total_lines += 1
            total_words += len(line.split())
            total_chars += len(line)
            for lvl in ("INFO", "WARNING", "ERROR"):
                if f" {lvl} " in line:
                    levels[lvl] += 1
            # words from the message part only (skip timestamp + level)
            message = line.split(maxsplit=3)[3] if len(line.split()) > 3 else ""
            words.update(w.lower() for w in re.findall(r"[A-Za-z]+", message))
    return total_lines, total_words, total_chars, levels, words


def write_report(path, stats):
    lines, words, chars, levels, wc = stats
    with open(path, "w") as f:
        f.write("=" * 40 + "\n SERVER LOG ANALYSIS REPORT\n" + "=" * 40 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\nSeverity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 most frequent words:\n")
        for i, (w, c) in enumerate(wc.most_common(5), 1):
            f.write(f"  {i}. {w:<12} {c}\n")


def main():
    generate_log(LOG_FILE)
    stats = analyze(LOG_FILE)
    write_report(REPORT_FILE, stats)
    with open(AUDIT_FILE, "a") as f:                # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    with open(REPORT_FILE) as f:
        print(f.read())
    print(f"Files created: {LOG_FILE}, {REPORT_FILE}, {AUDIT_FILE}")


if __name__ == "__main__":
    main()
