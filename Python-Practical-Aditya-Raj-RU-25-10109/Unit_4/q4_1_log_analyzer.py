# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import random
from collections import Counter
from datetime import datetime, timedelta

LOG_FILE, REPORT_FILE, AUDIT_FILE = "server.log", "report.txt", "audit.txt"

MESSAGES = {
    "INFO": ["User login successful", "Page loaded successfully", "Backup completed", "Cache refreshed"],
    "WARNING": ["Disk usage above 80 percent", "Slow response detected", "Memory usage high"],
    "ERROR": ["Database connection failed", "Null pointer exception", "Payment gateway timeout"],
}


def generate_log(path, n=25):
    random.seed(42)
    t = datetime(2026, 1, 15, 8, 0, 0)
    with open(path, "w") as f:                       # write mode
        for _ in range(n):
            t += timedelta(minutes=random.randint(1, 30))
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")


def analyze(path):
    lines = words = chars = 0
    levels = Counter()
    word_freq = Counter()
    with open(path, "r") as f:                       # read mode
        for line in f:
            lines += 1
            chars += len(line)
            tokens = line.split()
            words += len(tokens)
            levels[tokens[2]] += 1
            word_freq.update(w.lower() for w in tokens[3:])   # message words only
    return lines, words, chars, levels, word_freq


def main():
    generate_log(LOG_FILE)
    lines, words, chars, levels, freq = analyze(LOG_FILE)

    with open(REPORT_FILE, "w") as rep:              # write mode
        rep.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
        rep.write(f"Total lines     : {lines}\nTotal words     : {words}\nTotal characters: {chars}\n\n")
        rep.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            rep.write(f"  {lvl:<8}: {levels[lvl]}\n")
        rep.write("\nTop 5 frequent words (message text):\n")
        for rank, (w, c) in enumerate(freq.most_common(5), 1):
            rep.write(f"  {rank}. {w:<12} {c}\n")

    with open(AUDIT_FILE, "a") as aud:               # append mode
        aud.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

    with open(REPORT_FILE) as rep:
        print(rep.read())
    print(f"Files written: {LOG_FILE}, {REPORT_FILE}, {AUDIT_FILE} (appended)")


if __name__ == "__main__":
    main()
