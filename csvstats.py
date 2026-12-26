"""Column statistics for CSV files."""
import csv
import sys
from pathlib import Path


def read_rows(path: Path):
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        yield from reader, reader.fieldnames


def load(path: Path):
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return list(reader), reader.fieldnames or []


def column_numbers(rows, name):
    for row in rows:
        raw = (row.get(name) or "").strip()
        if not raw:
            continue
        try:
            yield float(raw)
        except ValueError:
            continue


def summarize(values):
    if not values:
        return None
    ordered = sorted(values)
    n = len(ordered)
    mid = ordered[n // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2
    return {
        "count": n,
        "min": ordered[0],
        "max": ordered[-1],
        "mean": sum(ordered) / n,
        "median": mid,
    }


def format_report(rows, names):
    lines = []
    for name in names:
        s = summarize(list(column_numbers(rows, name)))
        if s is None:
            continue
        lines.append(
            f"{name}: count={s['count']} min={s['min']:g} "
            f"max={s['max']:g} mean={s['mean']:.2f} median={s['median']:g}"
        )
    return "\n".join(lines) or "no numeric columns"


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    if not argv:
        print("usage: csvstats.py FILE.csv [more.csv ...]", file=sys.stderr)
        return 2
    for path in argv:
        rows, names = load(Path(path))
        print(f"== {path}")
        print(format_report(rows, names))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
