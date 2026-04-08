from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import time

from models import RecommendationResponse, Feedback, MetricsResponse
from database import init_db, insert_feedback
from engine import generate_recommendations
from utils import cache, calculate_precision_at_k, calculate_recall_at_k, calculate_ndcg_at_k

app = FastAPI(title="Recommendation System API")

@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/")
def read_root():
    return {"message": "Welcome to Recommendation System API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/recommend/{user_id}", response_model=RecommendationResponse)
def get_recommendations(user_id: int):
    start_time = time.time()
    cache_key = f"user_{user_id}"
    cached_data = cache.get(cache_key)
    
    if cached_data:
        time_taken = (time.time() - start_time) * 1000
        return RecommendationResponse(
            user_id=user_id,
            recommendations=cached_data,
            time_taken_ms=round(time_taken, 2),
            cached=True
        )
        
    recommendations = generate_recommendations(user_id, n=5)
    cache.set(cache_key, recommendations)
    
    time_taken = (time.time() - start_time) * 1000
    return RecommendationResponse(
        user_id=user_id,
        recommendations=recommendations,
        time_taken_ms=round(time_taken, 2),
        cached=False
    )

@app.post("/feedback")
def submit_feedback(feedback: Feedback):
    try:
        insert_feedback(feedback.user_id, feedback.content_id, feedback.interaction_type)
        # Invalidate cache
        cache_key = f"user_{feedback.user_id}"
        if cache_key in cache.store:
            del cache.store[cache_key]
        return {"status": "success", "message": "Feedback recorded."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/metrics", response_model=MetricsResponse)
def get_metrics():
    # Simulated ground truth evaluation for demonstration
    actual = [1, 3, 5]
    predicted = [1, 2, 3, 4, 5]
    return MetricsResponse(
        precision_at_5=calculate_precision_at_k(actual, predicted, 5),
        recall_at_5=calculate_recall_at_k(actual, predicted, 5),
        ndcg_at_5=calculate_ndcg_at_k(actual, predicted, 5)
    )
