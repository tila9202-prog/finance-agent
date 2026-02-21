from decimal import Decimal

class FinancePolicy:
    def __init__(self, cfg):
        self.cfg = cfg

    def determine_level(self, cash):
        if cash <= self.cfg.levels.level_1_max:
            return "L1"
        if cash <= self.cfg.levels.level_2_max:
            return "L2"
        if cash <= self.cfg.levels.level_3_max:
            return "L3"
        return "L4"

    def weights_for_level(self, level):
        return self.cfg.weights_by_level[level]

    def can_allocate(self, profit):
        return profit >= self.cfg.min_profit_to_allocate and self.cfg.personal_withdrawal_percent == Decimal("0")
