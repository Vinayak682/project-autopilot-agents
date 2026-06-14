import os
from supabase import create_client, Client
from dotenv import load_dotenv
from lib.types import CapabilityIndex, Decision, DemandSignal

load_dotenv()


class SupabaseManager:
    def __init__(self):
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_SERVICE_KEY")
        if not url or not key:
            raise ValueError("SUPABASE_URL and SUPABASE_SERVICE_KEY must be set")
        self.client: Client = create_client(url, key)

    def insert_capability_meter(self, data: CapabilityIndex) -> dict:
        result = self.client.table("capability_meter_history").insert({
            "capability_index": data.capability_index,
            "performance_score": data.performance_score,
            "precision_score": data.precision_score,
            "autonomy_score": data.autonomy_score,
            "evaluated_at": data.evaluated_at,
            "agent_details": data.agent_details,
        }).execute()
        return result.data[0] if result.data else {}

    def insert_decision(self, decision: Decision) -> dict:
        result = self.client.table("agent_decisions").insert({
            "agent": decision.agent,
            "action": decision.action,
            "reasoning": decision.reasoning,
            "outcome": decision.outcome,
            "cost_delta": decision.cost_delta,
            "timestamp": decision.timestamp,
        }).execute()
        return result.data[0] if result.data else {}

    def insert_demand_signal(self, signal: DemandSignal) -> dict:
        result = self.client.table("demand_signals").insert({
            "title": signal.title,
            "content": signal.content,
            "category": signal.category,
            "impact_level": signal.impact_level,
            "affected_regions": signal.affected_regions,
            "confidence_score": signal.confidence_score,
            "recommended_action": signal.recommended_action,
            "published_at": signal.published_at,
        }).execute()
        return result.data[0] if result.data else {}

    def get_recent_decisions(self, limit: int = 10) -> list[dict]:
        result = (
            self.client.table("agent_decisions")
            .select("*")
            .order("timestamp", desc=True)
            .limit(limit)
            .execute()
        )
        return result.data or []
