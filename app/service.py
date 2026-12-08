from dataclasses import dataclass


@dataclass
class RecommendationResult:
    user_id: str
    model: str
    score: float


def old_recommender(user_id: str) -> RecommendationResult:
    return RecommendationResult(user_id, "baseline-v1", 0.35)


def next_recommender(user_id: str) -> RecommendationResult:
    return RecommendationResult(user_id, "next-v2", 0.6)
