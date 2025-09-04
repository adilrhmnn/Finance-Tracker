import argparse, calendar
from pathlib import Path
from datetime import datetime
from .models import Transaction, parse_date
from .storage import add, read_all
from .analytics import filter_txns, monthly_summary, category_breakdown
from .charts import bar_monthly, pie_category

DATA_PATH = Path("data/ledger.csv")

def parse_args():
    p = argparse.ArgumentParser(prog="fin", description="Finance tracker")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add")
    a.add_argument("--date", required=True)
    a.add_argument("--type", required=True, choices=["income","expense"])
    a.add_argument("--amount", required=True, type=float)
    a.add_argument("--category", required=True)
    a.add_argument("--description", default="")

    imp = sub.add_parser("import")
    imp.add_argument("--file", required=True)

    ls = sub.add_parser("list")
    ls.add_argument("--from"); ls.add_argument("--to")
    ls.add_argument("--type", choices=["income","expense"])
    ls.add_argument("--category")

    sm = sub.add_parser("summary")
    sm.add_argument("--month")   # YYYY-MM

    cb = sub.add_parser("catbreak")
    cb.add_argument("--month", required=True)

    ch = sub.add_parser("chart")
    ch.add_argument("--kind", required=True, choices=["monthly","category"])
    ch.add_argument("--month"); ch.add_argument("--out", default="out/chart.png")
    return p.parse_args()

def month_bounds(ym: str):
    start = datetime.strptime(ym, "%Y-%m").date().replace(day=1)
    last = calendar.monthrange(start.year, start.month)[1]
    end = start.replace(day=last)
    return start, end

def print_table(rows, cols):
    if not rows: print("(no rows)"); return
    widths = [max(len(str(c)) for c in col) for col in zip(*([cols] + rows))]
    fmt = "  ".join("{:<" + str(w) + "}" for w in widths)
    print(fmt.format(*cols)); print(fmt.format(*["-"*w for w in widths]))
    for r in rows: print(fmt.format(*r))

def main():
    args = parse_args()
    if args.cmd == "add":
        t = Transaction(parse_date(args.date), args.type, args.amount, args.category, args.description)
        add(DATA_PATH, t); print("added")
    elif args.cmd == "import":
        src = Path(args.file)
        from .storage import read_all as read_csv
        txns = read_csv(src)
        for t in txns: add(DATA_PATH, t)
        print(f"imported {len(txns)}")
    elif args.cmd == "list":
        txns = read_all(DATA_PATH)
        start = parse_date(args.__dict__["from"]) if args.__dict__["from"] else None
        end = parse_date(args.__dict__["to"]) if args.__dict__["to"] else None
        fx = filter_txns(txns, start, end, args.type, args.category)
        rows = [[t.date.isoformat(), t.type, f"{t.amount:.2f}", t.category, t.description] for t in fx]
        print_table(rows, ["date","type","amount","category","description"])
    elif args.cmd == "summary":
        txns = read_all(DATA_PATH)
        if args.month:
            start, end = month_bounds(args.month)
            txns = filter_txns(txns, start, end)
        ms = monthly_summary(txns)
        rows = []
        for (y,m), v in sorted(ms.items()):
            rows.append([f"{y}-{m:02d}", f"{v['income']:.2f}", f"{v['expense']:.2f}", f"{v['net']:.2f}", f"{v['savings_rate']*100:.1f}%"])
        print_table(rows, ["month","income","expense","net","savings_rate"])
    elif args.cmd == "catbreak":
        start, end = month_bounds(args.month)
        txns = filter_txns(read_all(DATA_PATH), start, end)
        cats = category_breakdown(txns, include_income=False)
        total = sum(cats.values()) or 1.0
        rows = [[k, f"{v:.2f}", f"{(v/total)*100:.1f}%"] for k,v in sorted(cats.items())]
        print_table(rows, ["category","amount","share"])
    elif args.cmd == "chart":
        if args.kind == "monthly":
            ms = monthly_summary(read_all(DATA_PATH))
            bar_monthly(ms, Path(args.out)); print(f"saved {args.out}")
        else:
            if not args.month: raise SystemExit("--month is required for --kind category")
            start, end = month_bounds(args.month)
            cats = category_breakdown(filter_txns(read_all(DATA_PATH), start, end), include_income=False)
            pie_category(cats, Path(args.out)); print(f"saved {args.out}")

if __name__ == "__main__":
    main()

