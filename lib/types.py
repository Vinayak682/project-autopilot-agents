from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class EvaluationResult:
    score: float
    reasoning: str
    test_cases: list[dict] = field(default_factory=list)
    latency_ms: float = 0.0


@dataclass
class CapabilityIndex:
    capability_index: float
    performance_score: float
    precision_score: float
    autonomy_score: float
    evaluated_at: str
    agent_details: dict = field(default_factory=dict)


@dataclass
class Decision:
    agent: str
    action: str
    reasoning: str
    outcome: str
    cost_delta: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())


@dataclass
class DisruptionIncident:
    title: str
    date: str
    impact: str
    detected_time_s: float
    agent_response: str
    outcome: str


@dataclass
class DemandSignal:
    title: str
    content: str
    category: str
    impact_level: str
    affected_regions: list[str]
    confidence_score: float
    recommended_action: str
    published_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
