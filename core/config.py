from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class AllocationWeights:
    scale: Decimal
    infra: Decimal
    expansion: Decimal
    reserve: Decimal
    def normalized(self):
        total = self.scale + self.infra + self.expansion + self.reserve
        if total == Decimal("0"):
            return self
        return AllocationWeights(
            scale=self.scale / total,
            infra=self.infra / total,
            expansion=self.expansion / total,
            reserve=self.reserve / total,
        )

@dataclass(frozen=True)
class Levels:
    level_1_max: Decimal
    level_2_max: Decimal
    level_3_max: Decimal

@dataclass(frozen=True)
class FinanceConfig:
    currency: str
    personal_withdrawal_percent: Decimal
    mode: str
    levels: Levels
    default_weights: AllocationWeights
    weights_by_level: dict
    min_profit_to_allocate: Decimal

def default_config():
    default_weights = AllocationWeights(
        scale=Decimal("0.45"),
        infra=Decimal("0.25"),
        expansion=Decimal("0.20"),
        reserve=Decimal("0.10"),
    ).normalized()

    weights_by_level = {
        "L1": AllocationWeights(Decimal("0.40"), Decimal("0.30"), Decimal("0.15"), Decimal("0.15")).normalized(),
        "L2": AllocationWeights(Decimal("0.45"), Decimal("0.25"), Decimal("0.20"), Decimal("0.10")).normalized(),
        "L3": AllocationWeights(Decimal("0.50"), Decimal("0.22"), Decimal("0.20"), Decimal("0.08")).normalized(),
        "L4": AllocationWeights(Decimal("0.55"), Decimal("0.20"), Decimal("0.20"), Decimal("0.05")).normalized(),
    }

    return FinanceConfig(
        currency="USD",
        personal_withdrawal_percent=Decimal("0"),
        mode="EXPANSAO_TOTAL",
        levels=Levels(
            level_1_max=Decimal("500"),
            level_2_max=Decimal("2000"),
            level_3_max=Decimal("10000"),
        ),
        default_weights=default_weights,
        weights_by_level=weights_by_level,
        min_profit_to_allocate=Decimal("1.00"),
    )
