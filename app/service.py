from dataclasses import dataclass
from hashlib import sha256


@dataclass
class RecommendationResult:
    user_id: str
    model: str
    score: float


def old_recommender(user_id: str) -> RecommendationResult:
    score = int(sha256(user_id.encode()).hexdigest()[:4], 16) / 65535
    return RecommendationResult(user_id, "baseline-v1", round(score, 4))


def next_recommender(user_id: str) -> RecommendationResult:
    baseline = old_recommender(user_id)
    return RecommendationResult(user_id, "next-v2", round(0.15 + 0.85 * baseline.score, 4))
