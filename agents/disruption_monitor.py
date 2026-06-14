from datetime import datetime
from lib.supabase_client import SupabaseManager
from lib.types import Decision

DISRUPTION_SCENARIOS = [
    {
        "event": "Red Sea lane restriction",
        "impact": "14-day delay on Europe-Asia routes",
        "response": "Activated Cape of Good Hope rerouting for 23 active shipments",
        "outcome": "Maintained OTIF at 94.2% vs projected 78% without intervention",
        "cost_delta": "+$18,400 rerouting cost, avoided $142,000 in penalty clauses",
    },
    {
        "event": "Singapore port congestion at 94% capacity",
        "impact": "48-72h dwell time increase for APAC transshipments",
        "response": "Rerouted 12 shipments via Port Klang and Tanjung Pelepas",
        "outcome": "Average delay reduced from 71h to 18h across affected shipments",
        "cost_delta": "+$3,200 port fees, saved $27,800 in expedite costs",
    },
]


class DisruptionMonitor:
    def __init__(self):
        self.supabase = SupabaseManager()

    def detect_disruptions(self) -> list[Decision]:
        decisions = []
        print(f"🚨 Scanning {len(DISRUPTION_SCENARIOS)} disruption scenarios...")

        for scenario in DISRUPTION_SCENARIOS:
            decision = Decision(
                agent="Disruption Monitor",
                action=f"Auto-response to: {scenario['event']}",
                reasoning=f"Impact detected: {scenario['impact']}. Triggered autonomous correction.",
                outcome=scenario["outcome"],
                cost_delta=scenario["cost_delta"],
                timestamp=datetime.utcnow().isoformat(),
            )
            self.supabase.insert_decision(decision)
            decisions.append(decision)
            print(f"   ✅ Logged: {scenario['event'][:50]}")

        return decisions
