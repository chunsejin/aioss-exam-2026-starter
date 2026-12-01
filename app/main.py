from fastapi import FastAPI, Query

from app._release import RELEASE_SHA
from app.service import RecommendationResult, old_recommender

app = FastAPI(title="AI OSS Recommendation API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "sha": RELEASE_SHA}


@app.get("/recommendation")
def recommendation(user_id: str = Query(..., min_length=3)) -> RecommendationResult:
    # Starter behavior: route all traffic to the existing model.
    return old_recommender(user_id)
