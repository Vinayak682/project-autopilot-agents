#!/usr/bin/env python3
"""Seed initial test data into Supabase for development."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import datetime, timedelta
from lib.supabase_client import SupabaseManager
from lib.types import CapabilityIndex, Decision, DemandSignal


def seed():
    db = SupabaseManager()
    now = datetime.utcnow()

    print("Seeding capability_meter_history...")
    for i in range(7):
        db.insert_capability_meter(CapabilityIndex(
            capability_index=round(75 + i * 1.2, 2),
            performance_score=round(72 + i * 1.5, 2),
            precision_score=round(78 + i * 1.0, 2),
            autonomy_score=round(68 + i * 1.4, 2),
            evaluated_at=(now - timedelta(days=6 - i)).isoformat(),
        ))
    print("  ✅ 7 days of capability history")

    print("Seeding agent_decisions...")
    decisions = [
        Decision("Route Optimizer", "Rerouted 47 shipments via Memphis hub",
                 "DFW hub at 90% capacity due to weather", "Reduced ETA variance 12h", "+$2,400"),
        Decision("Demand Forecaster", "Increased SKU-2847 allocation 310%",
                 "EU demand surge detected with 94% confidence", "Stockout risk 31% → 2%", "-$890K revenue risk"),
        Decision("Supplier Manager", "Activated secondary supplier for Component B",
                 "Primary lead time 7d → 28d", "Supply continuity across 15 lines", "+$12,000"),
        Decision("Capability Evaluator", "Daily evaluation: index 81.7/100",
                 "Perf 81 × 0.3 + Prec 87 × 0.4 + Auto 69 × 0.3", "Index published to dashboard", "~$0.12"),
    ]
    for d in decisions:
        db.insert_decision(d)
    print(f"  ✅ {len(decisions)} agent decisions")

    print("Seeding demand_signals...")
    signals = [
        DemandSignal("Red Sea Disruption: 30% Rerouting to Cape of Good Hope",
                     "Houthi attacks forcing major carriers to reroute. Add 14 days buffer to EU-Asia schedules.",
                     "Disruption", "high", ["GCC", "Europe", "APAC"], 0.94,
                     "Pre-position 3 weeks safety stock for EU-bound SKUs", now.isoformat()),
        DemandSignal("Ramadan 2027 Demand Window Opens in 45 Days",
                     "GCC consumer demand forecast shows +180% surge. Omnichannel inventory positioning critical.",
                     "Forecast", "high", ["GCC", "MENA"], 0.91,
                     "Lock container capacity on Asia-Gulf routes by end of month", (now - timedelta(days=1)).isoformat()),
        DemandSignal("Singapore Port Congestion: Dwell Times +48h",
                     "Port Klang and Tanjung Pelepas offering faster clearance as alternatives.",
                     "Shipping", "medium", ["APAC", "SEA"], 0.87,
                     "Route APAC transshipments via Port Klang for next 2 weeks", (now - timedelta(days=2)).isoformat()),
    ]
    for s in signals:
        db.insert_demand_signal(s)
    print(f"  ✅ {len(signals)} demand signals")

    print("\n✅ Seed complete. Refresh your portfolio to see live data.")


if __name__ == "__main__":
    seed()
