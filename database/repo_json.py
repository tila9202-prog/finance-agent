import json
import os
from finance_agent.core.models import Transaction, AllocationPlan

class JsonRepo:
    def __init__(self, path):
        self.path = path

    def _load(self):
        if not os.path.exists(self.path):
            return {"transactions": [], "allocations": []}
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save(self, data):
        d = os.path.dirname(self.path)
        if d:
            os.makedirs(d, exist_ok=True)
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, self.path)

    def add_transaction(self, txn):
        data = self._load()
        data.setdefault("transactions", [])
        data["transactions"].append(txn.to_json())
        self._save(data)

    def list_transactions(self):
        data = self._load()
        items = list(data.get("transactions", []))
        return [Transaction.from_json(t) for t in items]

    def add_allocation(self, plan):
        data = self._load()
        data.setdefault("allocations", [])
        data["allocations"].append(plan.to_json())
        self._save(data)

    def list_allocations(self):
        data = self._load()
        items = list(data.get("allocations", []))
        return [AllocationPlan.from_json(a) for a in items]
