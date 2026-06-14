from datetime import datetime
from lib.anthropic_client import AnthropicManager
from lib.supabase_client import SupabaseManager
from lib.types import CapabilityIndex, Decision


class CapabilityEvaluator:
    def __init__(self):
        self.anthropic = AnthropicManager()
        self.supabase = SupabaseManager()

    def run(self) -> CapabilityIndex:
        print("🔍 Running Performance Evaluator...")
        perf = self.anthropic.evaluate_performance()
        print(f"   Performance: {perf.score:.1f}/100 ({perf.latency_ms:.0f}ms avg)")

        print("🔍 Running Precision Auditor...")
        prec = self.anthropic.evaluate_precision()
        print(f"   Precision: {prec.score:.1f}/100")

        print("🔍 Running Autonomy Scorer...")
        auto = self.anthropic.evaluate_autonomy()
        print(f"   Autonomy: {auto.score:.1f}/100")

        # Weighted aggregate: performance 30%, precision 40%, autonomy 30%
        index = (perf.score * 0.3) + (prec.score * 0.4) + (auto.score * 0.3)

        capability = CapabilityIndex(
            capability_index=round(index, 2),
            performance_score=round(perf.score, 2),
            precision_score=round(prec.score, 2),
            autonomy_score=round(auto.score, 2),
            evaluated_at=datetime.utcnow().isoformat(),
            agent_details={
                "performance_reasoning": perf.reasoning,
                "precision_reasoning": prec.reasoning,
                "autonomy_reasoning": auto.reasoning,
                "avg_latency_ms": perf.latency_ms,
            },
        )

        print(f"\n✅ Capability Index: {index:.1f}/100")
        print(f"   Saving to Supabase...")
        self.supabase.insert_capability_meter(capability)

        # Log as agent decision
        decision = Decision(
            agent="Capability Evaluator",
            action=f"Daily evaluation complete — index {index:.1f}/100",
            reasoning=f"Perf {perf.score:.0f} × 0.3 + Prec {prec.score:.0f} × 0.4 + Auto {auto.score:.0f} × 0.3",
            outcome=f"Capability index updated to {index:.1f}",
            cost_delta="~$0.12",
        )
        self.supabase.insert_decision(decision)

        return capability
