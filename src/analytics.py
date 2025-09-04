from collections import defaultdict
from datetime import date
from typing import Iterable, Dict, Tuple, List
from .models import Transaction

def filter_txns(txns: Iterable[Transaction],
                start: date | None = None,
                end: date | None = None,
                type_: str | None = None,
                category: str | None = None) -> List[Transaction]:
    out: List[Transaction] = []
    for t in txns:
        if start and t.date < start: continue
        if end and t.date > end: continue
        if type_ and t.type != type_: continue
        if category and t.category != category: continue
        out.append(t)
    return out

def monthly_summary(txns: Iterable[Transaction]) -> Dict[Tuple[int,int], Dict[str,float]]:
    acc: Dict[Tuple[int,int], Dict[str,float]] = defaultdict(lambda: {"income":0.0,"expense":0.0})
    for t in txns:
        key = (t.date.year, t.date.month)
        acc[key][t.type] += t.amount
    for v in acc.values():
        v["net"] = v["income"] - v["expense"]
        v["savings_rate"] = (v["net"]/v["income"]) if v["income"] else 0.0
    return dict(acc)

def category_breakdown(txns: Iterable[Transaction], include_income: bool = False) -> Dict[str,float]:
    acc: Dict[str,float] = defaultdict(float)
    for t in txns:
        if t.type == "income" and not include_income: continue
        acc[t.category] += t.amount
    return dict(acc)
