import os
import time
import json
from anthropic import Anthropic
from dotenv import load_dotenv
from lib.types import EvaluationResult

load_dotenv()

MODEL = "claude-opus-4-6"

SUPPLY_CHAIN_QUERIES = [
    "Analyze current Red Sea shipping disruption impact on GCC inventory levels",
    "Forecast Ramadan 2027 demand surge for consumer electronics in UAE",
    "Evaluate alternative routing options if Singapore port reaches 90% capacity",
]


class AnthropicManager:
    def __init__(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY must be set")
        self.client = Anthropic(api_key=api_key)

    def evaluate_performance(self) -> EvaluationResult:
        scores = []
        latencies = []

        for query in SUPPLY_CHAIN_QUERIES:
            start = time.time()
            response = self.client.messages.create(
                model=MODEL,
                max_tokens=512,
                thinking={"type": "adaptive"},
                messages=[{"role": "user", "content": query}],
            )
            latency_ms = (time.time() - start) * 1000
            latencies.append(latency_ms)

            # Score based on latency: <3s=100, <6s=80, <10s=60, else=40
            if latency_ms < 3000:
                scores.append(100)
            elif latency_ms < 6000:
                scores.append(80)
            elif latency_ms < 10000:
                scores.append(60)
            else:
                scores.append(40)

        avg_score = sum(scores) / len(scores)
        avg_latency = sum(latencies) / len(latencies)

        return EvaluationResult(
            score=avg_score,
            reasoning=f"Avg latency {avg_latency:.0f}ms across {len(SUPPLY_CHAIN_QUERIES)} queries",
            latency_ms=avg_latency,
        )

    def evaluate_precision(self) -> EvaluationResult:
        prompt = """You are a supply chain AI evaluator. Score your own precision on this task:

Analyze this disruption scenario and provide a structured JSON response:
- Event: Red Sea shipping lanes restricted due to Houthi attacks
- Affected routes: Europe-Asia via Suez Canal
- Rerouting option: Cape of Good Hope (+14 days, +$800/TEU)

Return JSON with keys: impact_assessment (string), affected_skus_estimate (int),
recommended_action (string), confidence (float 0-1), cost_impact_usd (int)"""

        response = self.client.messages.create(
            model=MODEL,
            max_tokens=1024,
            thinking={"type": "adaptive"},
            messages=[{"role": "user", "content": prompt}],
        )

        text = next((b.text for b in response.content if hasattr(b, "text")), "")

        # Check for structured JSON in response
        try:
            start = text.find("{")
            end = text.rfind("}") + 1
            if start >= 0 and end > start:
                parsed = json.loads(text[start:end])
                required_keys = {"impact_assessment", "recommended_action", "confidence"}
                score = 100.0 if required_keys.issubset(parsed.keys()) else 70.0
            else:
                score = 50.0
        except json.JSONDecodeError:
            score = 40.0

        return EvaluationResult(
            score=score,
            reasoning="Precision scored on structured output completeness and JSON validity",
        )

    def evaluate_autonomy(self) -> EvaluationResult:
        prompt = """You are an autonomous supply chain agent. Without human intervention,
decide what actions to take given:
- OTIF rate dropped from 97.2% to 91.4% in last 24 hours
- Root cause: 3 carriers simultaneously hit capacity
- Budget for emergency action: $50,000

List exactly 3 autonomous decisions you would make, with expected outcomes."""

        response = self.client.messages.create(
            model=MODEL,
            max_tokens=1024,
            thinking={"type": "adaptive"},
            messages=[{"role": "user", "content": prompt}],
        )

        text = next((b.text for b in response.content if hasattr(b, "text")), "")

        # Score on decision quality indicators
        decision_count = sum(1 for marker in ["1.", "2.", "3."] if marker in text)
        has_outcomes = "outcome" in text.lower() or "expect" in text.lower() or "result" in text.lower()
        has_numbers = any(char.isdigit() for char in text)

        score = 40.0
        if decision_count >= 3:
            score += 30.0
        if has_outcomes:
            score += 20.0
        if has_numbers:
            score += 10.0

        return EvaluationResult(
            score=min(score, 100.0),
            reasoning=f"Autonomy: {decision_count}/3 decisions, outcomes={'yes' if has_outcomes else 'no'}",
        )

    def generate_demand_signal(self, context: dict) -> dict:
        prompt = f"""You are a supply chain intelligence analyst. Generate a daily demand signal post.

Current market context:
{json.dumps(context, indent=2)}

Return a JSON object with these exact keys:
- title: string (compelling headline, max 80 chars)
- content: string (2-3 sentence insight, supply chain focused)
- category: one of [Shipping, Disruption, Forecast, Market, Regulatory]
- impact_level: one of [high, medium, low]
- affected_regions: array of region strings (e.g. ["GCC", "APAC"])
- confidence_score: float between 0.7 and 0.99
- recommended_action: string (specific action for supply chain managers)

Return only valid JSON, no markdown."""

        response = self.client.messages.create(
            model=MODEL,
            max_tokens=1024,
            thinking={"type": "adaptive"},
            messages=[{"role": "user", "content": prompt}],
        )

        text = next((b.text for b in response.content if hasattr(b, "text")), "{}")
        start = text.find("{")
        end = text.rfind("}") + 1
        return json.loads(text[start:end]) if start >= 0 else {}
