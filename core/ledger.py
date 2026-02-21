from decimal import Decimal
from finance_agent.core.models import q2

class Ledger:
    @staticmethod
    def summarize(currency, txns):
        income = Decimal("0")
        expense = Decimal("0")

        for t in txns:
            if t.type == "INCOME":
                income += t.amount
            if t.type == "EXPENSE":
                expense += t.amount

        profit = income - expense
        return {
            "currency": currency,
            "income": q2(income),
            "expense": q2(expense),
            "profit": q2(profit),
            "cash": q2(profit),
            "count": len(txns),
        }
