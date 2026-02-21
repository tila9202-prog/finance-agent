from decimal import Decimal
from finance_agent.core.config import default_config
from finance_agent.core.models import Transaction
from finance_agent.core.ledger import Ledger
from finance_agent.core.policy import FinancePolicy
from finance_agent.core.allocator import Allocator
from finance_agent.database.repo_json import JsonRepo

def main():
    repo = JsonRepo("finance_agent_data/data.json")
    cfg = default_config()

    while True:
        print("\n1) Entrada")
        print("2) Despesa")
        print("3) Relatório")
        print("4) Rodar ciclo")
        print("0) Sair")
        c = input("Escolha: ")

        if c == "1":
            v = Decimal(input("Valor USD: "))
            repo.add_transaction(Transaction.create("INCOME", v, "income"))
        if c == "2":
            v = Decimal(input("Valor USD: "))
            repo.add_transaction(Transaction.create("EXPENSE", v, "expense"))
        if c == "3":
            tx = repo.list_transactions()
            r = Ledger.summarize(cfg.currency, tx)
            print(r)
        if c == "4":
            tx = repo.list_transactions()
            r = Ledger.summarize(cfg.currency, tx)
            policy = FinancePolicy(cfg)
            allocator = Allocator(policy)
            plan = allocator.build_plan(r["cash"], r["profit"])
            print(plan.to_json() if plan else "Sem lucro suficiente")
        if c == "0":
            break

if __name__ == "__main__":
    main()
