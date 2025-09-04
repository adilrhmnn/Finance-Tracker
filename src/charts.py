from pathlib import Path
import matplotlib.pyplot as plt

def bar_monthly(data: dict, out: Path):
    keys = sorted(data.keys())
    labels = [f"{y}-{m:02d}" for (y, m) in keys]
    inc = [data[k]["income"] for k in keys]
    exp = [data[k]["expense"] for k in keys]
    fig = plt.figure()
    x = range(len(keys))
    plt.bar(x, inc, label="income")
    plt.bar(x, exp, label="expense")
    plt.xticks(list(x), labels, rotation=45, ha="right")
    plt.ylabel("Amount")
    plt.legend()
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)

def pie_category(cat_totals: dict, out: Path):
    labels = list(cat_totals.keys())
    vals = list(cat_totals.values())
    fig = plt.figure()
    plt.pie(vals, labels=labels, autopct="%1.1f%%")
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)
    plt.close(fig)
