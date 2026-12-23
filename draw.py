"""Draw a word on a GitHub contribution graph.

Every commit this script makes is one dot of paint, not work.
More dots on a day make its square a darker green.

    python draw.py            show the drawing
    python draw.py --paint    make the commits (run it in an empty repository)
"""
import datetime as dt
import subprocess
import sys

WORD = "DHRUBAJYOTI"
NAME, EMAIL = "KyRo7777", "243405015+KyRo7777@users.noreply.github.com"
ZONE = dt.timezone(dt.timedelta(hours=5, minutes=30))

# First day, last day, Sunday where the word starts, dots on a letter square.
# Every other square gets one dot.
YEARS = [
    (dt.date(2025, 1, 1), dt.date(2025, 12, 31), dt.date(2025, 1, 19), 4),
    (dt.date(2026, 1, 1), dt.date(2026, 12, 20), dt.date(2026, 1, 18), 9),
]

# Days that already had real commits. They need less paint, or none.
WORKED = {"2025-11-11": 1, "2025-11-13": 5, "2026-03-15": 1, "2026-08-19": 10,
          "2026-08-20": 4, "2026-09-15": 3, "2026-09-17": 6}

FONT = {letter: rows.split() for letter, rows in {
    "A": "010 101 111 101 101", "B": "110 101 110 101 110", "C": "011 100 100 100 011",
    "D": "110 101 101 101 110", "E": "111 100 110 100 111", "F": "111 100 110 100 100",
    "G": "0111 1000 1011 1001 0111", "H": "101 101 111 101 101", "I": "1 1 1 1 1",
    "J": "001 001 001 101 010", "K": "101 101 110 101 101", "L": "100 100 100 100 111",
    "M": "10001 11011 10101 10001 10001", "N": "1001 1101 1011 1001 1001",
    "O": "111 101 101 101 111", "P": "110 101 110 100 100", "Q": "0110 1001 1001 1011 0111",
    "R": "110 101 110 101 101", "S": "011 100 010 001 110", "T": "111 010 010 010 010",
    "U": "101 101 101 101 111", "V": "101 101 101 101 010",
    "W": "10001 10001 10101 11011 10001", "X": "101 101 010 101 101",
    "Y": "10001 01010 00100 00100 00100", "Z": "111 001 010 100 111", " ": "0 0 0 0 0",
}.items()}


def letter_square(day, start):
    """Is this day part of a letter? Rows run Sunday to Saturday, letters use Monday to Friday."""
    rows = ["0".join(FONT[letter][r] for letter in WORD) for r in range(5)]
    column, row = divmod((day - start).days, 7)
    return 1 <= row <= 5 and 0 <= column < len(rows[0]) and rows[row - 1][column] == "1"


def paint():
    """Return {day: dots}."""
    dots = {}
    for first, last, start, letter in YEARS:
        for i in range((last - first).days + 1):
            day = first + dt.timedelta(days=i)
            need = (letter if letter_square(day, start) else 1) - WORKED.get(day.isoformat(), 0)
            if need > 0:
                dots[day] = need
    return dots


def show():
    """Return the drawing as text, one block per year."""
    blocks = []
    for first, last, start, _ in YEARS:
        sunday = first - dt.timedelta(days=(first.weekday() + 1) % 7)
        weeks = (last - sunday).days // 7 + 1
        lines = []
        for row in range(7):
            days = [sunday + dt.timedelta(days=7 * week + row) for week in range(weeks)]
            lines.append("".join(" " if not first <= day <= last else "█" if letter_square(day, start) else "·"
                                 for day in days).rstrip())
        blocks.append(f"{first.year}\n" + "\n".join(lines))
    return "\n\n".join(blocks)


def commit(dots):
    """Make every commit with one git fast-import. Each commit adds one dot to paint.csv."""
    table, stream = ["date,dots"], []
    for day, need in dots.items():
        table.append("")
        noon = int(dt.datetime(day.year, day.month, day.day, 12, tzinfo=ZONE).timestamp())
        for dot in range(1, need + 1):
            table[-1] = f"{day},{dot}"
            message, data = f"Paint {day}, dot {dot} of {need}", "\n".join(table) + "\n"
            stream.append(f"commit refs/heads/main\ncommitter {NAME} <{EMAIL}> {noon} +0530\n"
                          f"data {len(message)}\n{message}\n"
                          f"M 100644 inline paint.csv\ndata {len(data)}\n{data}\n")
    subprocess.run(["git", "fast-import", "--quiet"], input="".join(stream).encode(), check=True)
    subprocess.run(["git", "checkout", "--quiet", "main"], check=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    dots = paint()
    print(show(), f"\n\n{sum(dots.values())} commits on {len(dots)} days")
    if "--paint" in sys.argv:
        if subprocess.run(["git", "rev-parse", "--verify", "--quiet", "main"], capture_output=True).returncode == 0:
            raise SystemExit("main already has commits. Run this in an empty repository.")
        commit(dots)
