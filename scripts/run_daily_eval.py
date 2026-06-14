#!/usr/bin/env python3
"""Daily agent execution — runs all 3 agents in sequence."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.capability_evaluator import CapabilityEvaluator
from agents.disruption_monitor import DisruptionMonitor
from agents.demand_signal_generator import DemandSignalGenerator


def main():
    print("=" * 60)
    print("🚀 PROJECT AUTOPILOT — DAILY AGENT EXECUTION")
    print("=" * 60)

    errors = []

    print("\n[1/3] CAPABILITY METER EVALUATION")
    print("-" * 40)
    try:
        evaluator = CapabilityEvaluator()
        result = evaluator.run()
        print(f"✅ Index: {result.capability_index}/100")
    except Exception as e:
        errors.append(f"CapabilityEvaluator: {e}")
        print(f"❌ Failed: {e}")

    print("\n[2/3] DISRUPTION MONITOR")
    print("-" * 40)
    try:
        monitor = DisruptionMonitor()
        decisions = monitor.detect_disruptions()
        print(f"✅ Logged {len(decisions)} disruption decisions")
    except Exception as e:
        errors.append(f"DisruptionMonitor: {e}")
        print(f"❌ Failed: {e}")

    print("\n[3/3] DEMAND SIGNAL GENERATOR")
    print("-" * 40)
    try:
        generator = DemandSignalGenerator()
        signal = generator.run()
        print(f"✅ Published: {signal.title}")
    except Exception as e:
        errors.append(f"DemandSignalGenerator: {e}")
        print(f"❌ Failed: {e}")

    print("\n" + "=" * 60)
    if errors:
        print(f"⚠️  Completed with {len(errors)} error(s):")
        for err in errors:
            print(f"   - {err}")
        sys.exit(1)
    else:
        print("✅ ALL AGENTS COMPLETED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    main()
