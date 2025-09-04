from dataclasses import dataclass
from datetime import datetime, date

VALID_TYPES = {"income", "expense"}

def parse_date(s: str) -> date:
    return datetime.strptime(s, "%Y-%m-%d").date()

@dataclass(frozen=True)
class Transaction:
    date: date
    type: str
    amount: float
    category: str
    description: str = ""

    @staticmethod
    def from_row(row: dict) -> "Transaction":
        d = parse_date(row["date"])
        t = row["type"].strip().lower()
        if t not in VALID_TYPES: raise ValueError("type must be 'income' or 'expense'")
        amt = float(row["amount"])
        if amt <= 0: raise ValueError("amount must be > 0")
        cat = row["category"].strip()
        desc = row.get("description", "").strip()
        return Transaction(d, t, amt, cat, desc)

    def to_row(self) -> dict:
        return {
            "date": self.date.strftime("%Y-%m-%d"),
            "type": self.type,
            "amount": f"{self.amount:.2f}",
            "category": self.category,
            "description": self.description,
        }
