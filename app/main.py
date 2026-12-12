from fastapi import FastAPI, Query

from app._release import CAMPUS_ID, RELEASE_RUN_ID
from app.service import RecommendationResult, old_recommender

app = FastAPI(title="Campus Course Recommendation API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "run_id": RELEASE_RUN_ID, "campus_id": CAMPUS_ID}


@app.get("/recommendation")
def recommendation(user_id: str = Query(..., min_length=3)) -> RecommendationResult:
    # TODO WEEK10: select the model and handle a failure of the new model.
    return old_recommender(user_id)
