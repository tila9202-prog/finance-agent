import os
from decimal import Decimal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from finance_agent.core.config import default_config
from finance_agent.core.ledger import Ledger
from finance_agent.core.policy import FinancePolicy
from finance_agent.core.allocator import Allocator
from finance_agent.core.models import Transaction
from finance_agent.database.repo_json import JsonRepo

DATA_PATH = os.environ.get("FINANCE_DATA_PATH", "finance_agent_data/data.json")
os.makedirs(os.path.dirname(DATA_PATH) or ".", exist_ok=True)

app = FastAPI(title="Finance Agent API", version="4.0.0")

class TxnIn(BaseModel):
    type: str
    amount: Decimal
    category: str = "uncategorized"
    note: str = ""

def repo():
    return JsonRepo(DATA_PATH)

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/transactions")
def create_transaction(body: TxnIn):
    ttype = body.type.strip().upper()
    if ttype not in ("INCOME", "EXPENSE"):
        raise HTTPException(status_code=400, detail="type must be INCOME or EXPENSE")

    try:
        txn = Transaction.create(ttype, body.amount, body.category, body.note)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    r = repo()
    r.add_transaction(txn)
    return txn.to_json()

@app.get("/transactions")
def list_transactions():
    r = repo()
    txns = r.list_transactions()
    txns_sorted = sorted(txns, key=lambda x: x.ts, reverse=True)
    return [t.to_json() for t in txns_sorted]

@app.get("/report")
def report():
    cfg = default_config()
    r = repo()
    txns = r.list_transactions()
    s = Ledger.summarize(cfg.currency, txns)

    return {
        "currency": s["currency"],
        "income": str(s["income"]),
        "expense": str(s["expense"]),
        "profit": str(s["profit"]),
        "cash": str(s["cash"]),
        "count": s["count"],
    }

@app.post("/cycle")
def run_cycle(persist: bool = True):
    cfg = default_config()
    r = repo()
    txns = r.list_transactions()
    s = Ledger.summarize(cfg.currency, txns)

    policy = FinancePolicy(cfg)
    allocator = Allocator(policy)
    plan = allocator.build_plan(s["cash"], s["profit"])

    if plan is None:
        return {"generated": False, "reason": "no_plan"}

    if persist:
        r.add_allocation(plan)

    return {
        "generated": True,
        "persisted": persist,
        "plan": plan.to_json(),
    }

@app.get("/allocations")
def list_allocations():
    r = repo()
    allocs = r.list_allocations()
    allocs_sorted = sorted(allocs, key=lambda x: x.ts, reverse=True)
    return
