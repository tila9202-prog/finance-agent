from finance_agent.core.models import AllocationLine, AllocationPlan, q2

class Allocator:
    def __init__(self, policy):
        self.policy = policy

    def build_plan(self, cash, profit):
        level = self.policy.determine_level(cash)
        if not self.policy.can_allocate(profit):
            return None

        w = self.policy.weights_for_level(level)

        scale = q2(profit * w.scale)
        infra = q2(profit * w.infra)
        expansion = q2(profit * w.expansion)
        reserve = q2(profit * w.reserve)

        lines = [
            AllocationLine("SCALE", scale),
            AllocationLine("INFRA", infra),
            AllocationLine("EXPANSION", expansion),
            AllocationLine("RESERVE", reserve),
        ]

        return AllocationPlan.create(level, profit, lines)
