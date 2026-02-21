from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from uuid import uuid4

def utc_now_iso():
    return datetime.now(timezone.utc).isoformat()

def q2(x):
    return x.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def new_id(prefix):
    return f"{prefix}_{uuid4().hex[:12]}"

@dataclass(frozen=True)
class Transaction:
    id: str
    ts: str
    type: str
    amount: Decimal
    category: str
    note: str

    @staticmethod
    def create(txn_type, amount, category, note=""):
        amt = q2(amount)
        if amt <= Decimal("0"):
            raise ValueError("amount must be > 0")
        return Transaction(
            id=new_id("txn"),
            ts=utc_now_iso(),
            type=txn_type,
            amount=amt,
            category=(category or "uncategorized").strip(),
            note=(note or "").strip(),
        )

    def to_json(self):
        d = asdict(self)
        d["amount"] = str(self.amount)
        return d

    @staticmethod
    def from_json(d):
        return Transaction(
            id=str(d["id"]),
            ts=str(d["ts"]),
            type=str(d["type"]),
            amount=Decimal(str(d["amount"])),
            category=str(d.get("category", "")),
            note=str(d.get("note", "")),
        )

@dataclass(frozen=True)
class AllocationLine:
    bucket: str
    amount: Decimal

    def to_json(self):
        return {"bucket": self.bucket, "amount": str(q2(self.amount))}

    @staticmethod
    def from_json(d):
        return AllocationLine(
            bucket=str(d["bucket"]),
            amount=Decimal(str(d["amount"])),
        )

@dataclass(frozen=True)
class AllocationPlan:
    id: str
    ts: str
    level: str
    profit: Decimal
    lines: list

    @staticmethod
    def create(level, profit, lines):
        profit = q2(profit)
        lines2 = [AllocationLine(l.bucket, q2(l.amount)) for l in lines]
        return AllocationPlan(
            id=new_id("alloc"),
            ts=utc_now_iso(),
            level=level,
            profit=profit,
            lines=lines2,
        )

    def to_json(self):
        return {
            "id": self.id,
            "ts": self.ts,
            "level": self.level,
            "profit": str(q2(self.profit)),
            "lines": [l.to_json() for l in self.lines],
        }

    @staticmethod
    def from_json(d):
        return AllocationPlan(
            id=str(d["id"]),
            ts=str(d["ts"]),
            level=str(d["level"]),
            profit=Decimal(str(d["profit"])),
            lines=[AllocationLine.from_json(x) for x in list(d.get("lines", []))],
        )
