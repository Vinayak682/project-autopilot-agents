from datetime import datetime
from lib.anthropic_client import AnthropicManager
from lib.supabase_client import SupabaseManager
from lib.types import DemandSignal


MARKET_CONTEXTS = [
    {
        "red_sea_status": "Lanes restricted, 30% of container traffic rerouting via Cape of Good Hope",
        "gcc_demand": "Ramadan 2027 window opens in 45 days, seasonal surge forecast +180%",
        "semiconductor_supply": "TSMC Q3 capacity allocation tightening, lead times extending to 26 weeks",
        "focus_region": "GCC",
        "focus_category": "Forecast",
    },
    {
        "port_congestion": "Singapore at 91% capacity, Port Klang offering 12h faster clearance",
        "fuel_surcharge": "Bunker fuel up 8.4% MoM, carriers filing GRI effective next month",
        "apac_demand": "Electronics demand in Vietnam manufacturing sector up 23% QoQ",
        "focus_region": "APAC",
        "focus_category": "Shipping",
    },
    {
        "regulatory": "EU Carbon Border Adjustment Mechanism adds $45-120/tonne on imports from Oct",
        "inventory": "Global safety stock levels at 12-year low; buffer days down to 18 from 31",
        "nearshoring": "Mexico nearshoring surge — industrial park vacancy rate fell to 1.2%",
        "focus_region": "Europe",
        "focus_category": "Regulatory",
    },
]


class DemandSignalGenerator:
    def __init__(self):
        self.anthropic = AnthropicManager()
        self.supabase = SupabaseManager()

    def fetch_market_data(self) -> dict:
        # Rotate context daily based on day of year
        day_index = datetime.utcnow().timetuple().tm_yday % len(MARKET_CONTEXTS)
        return MARKET_CONTEXTS[day_index]

    def generate_signal(self, market_data: dict) -> DemandSignal:
        raw = self.anthropic.generate_demand_signal(market_data)

        return DemandSignal(
            title=raw.get("title", "Supply Chain Intelligence Update"),
            content=raw.get("content", ""),
            category=raw.get("category", "Market"),
            impact_level=raw.get("impact_level", "medium"),
            affected_regions=raw.get("affected_regions", []),
            confidence_score=float(raw.get("confidence_score", 0.85)),
            recommended_action=raw.get("recommended_action", "Monitor situation"),
            published_at=datetime.utcnow().isoformat(),
        )

    def publish_signal(self, signal: DemandSignal) -> dict:
        return self.supabase.insert_demand_signal(signal)

    def run(self) -> DemandSignal:
        print("📡 Fetching market data...")
        market_data = self.fetch_market_data()

        print("🤖 Generating AI demand signal...")
        signal = self.generate_signal(market_data)
        print(f"   Title: {signal.title}")
        print(f"   Category: {signal.category} | Impact: {signal.impact_level}")

        print("📤 Publishing to Supabase...")
        self.publish_signal(signal)
        print("✅ Daily signal published")

        return signal
