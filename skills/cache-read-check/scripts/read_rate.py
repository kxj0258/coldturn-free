"""Check request-level input counters. Takes only numeric arguments, never a log path."""
import re
import sys


HELP = """Usage (Python 3.8 or later)
  python read_rate.py claude INPUT,READ,WRITE [INPUT,READ,WRITE ...]
  python read_rate.py codex TOTAL,READ [TOTAL,READ ...]

Claude INPUT excludes cache reads and writes. Codex TOTAL includes cache reads.
Pass digits only, without thousands separators. Give one complete tuple per
distinct request. Omit transcripts, IDs, timestamps and file paths.

Examples
  python read_rate.py claude 600,9000,400 100,0,0
  python read_rate.py codex 10000,9000 100,0
"""


def parse(client, row, position):
    fields = row.split(",")
    claude = client == "claude"
    prefix = f"Row {position}. "
    if len(fields) != (3 if claude else 2):
        required = "INPUT,READ,WRITE" if claude else "TOTAL,READ"
        raise ValueError(prefix + "Expected " + required + ". A missing count is unknown.")
    if any(not re.fullmatch(r"[0-9]{1,18}", field) for field in fields):
        raise ValueError(prefix + "Use unsigned whole numbers of 1 to 18 digits.")
    counts = [int(v) for v in fields]
    total = sum(counts) if claude else counts[0]
    read = counts[1]
    if read > total:
        raise ValueError(prefix + "Cached input exceeds total input. Check the fields.")
    return total, read


def rate(total, read):
    if not total:
        return "n/a"
    # Round to the nearest hundredth of a percent without floating-point error.
    basis_points = (read * 10000 + total // 2) // total
    return f"{basis_points // 100}.{basis_points % 100:02d}%"


def display(label, total, read):
    print(f"{label}\t{total}\t{read}\t{total - read}\t{rate(total, read)}")


def main(args):
    if args in (["--help"], ["-h"]):
        print(HELP, end="")
        return 0
    if len(args) < 2 or args[0] not in ("claude", "codex"):
        print(HELP, file=sys.stderr, end="")
        return 2
    # Validate every tuple before printing any totals.
    try:
        rows = [parse(args[0], row, i) for i, row in enumerate(args[1:], 1)]
    except ValueError as problem:
        print(problem, file=sys.stderr)
        return 2
    if len(set(rows)) != len(rows):
        print("Repeated totals and reads. All rows counted. Check that each row is a separate request.",
              file=sys.stderr)
    print("request\ttotal_input\tcache_read\toutside_cache\tread_share")
    for index, (total, read) in enumerate(rows, 1):
        display(index, total, read)
    if len(rows) > 1:
        display("pooled", sum(t for t, _ in rows), sum(r for _, r in rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
