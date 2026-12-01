from app.service import next_recommender, old_recommender


def test_recommender_scores_stay_in_range() -> None:
    baseline = old_recommender("demo-user")
    candidate = next_recommender("demo-user")
    assert baseline.model == "baseline-v1"
    assert candidate.model == "next-v2"
    assert 0 <= baseline.score <= candidate.score <= 1
