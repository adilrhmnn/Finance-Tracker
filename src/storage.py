import csv
from pathlib import Path
from typing import List
from .models import Transaction

HEADER = ["date", "type", "amount", "category", "description"]

def ensure_file(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open("w", newline="") as f:
            csv.DictWriter(f, fieldnames=HEADER).writeheader()

def read_all(path: Path) -> List[Transaction]:
    ensure_file(path)
    with path.open() as f:
        rdr = csv.DictReader(f)
        return [Transaction.from_row(r) for r in rdr]

def write_all(path: Path, txns: List[Transaction]) -> None:
    ensure_file(path)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=HEADER)
        w.writeheader()
        for t in txns:
            w.writerow(t.to_row())

def add(path: Path, t: Transaction) -> None:
    txns = read_all(path)
    if t not in txns:
        txns.append(t)
    write_all(path, txns)
