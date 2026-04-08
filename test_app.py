import pytest
from fastapi.testclient import TestClient
from app import app
import os

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    # Setup test database and seed
    from database import init_db
    import seed
    
    # ensure clean db for tests
    if os.path.exists("recommender.db"):
        os.remove("recommender.db")
        
    seed.seed_data()
    yield
    
    # Teardown
    if os.path.exists("recommender.db"):
        os.remove("recommender.db")

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Recommendation System API"}

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_recommendation_cold_start():
    # User 10 has no interactions, should be cold start (handled gracefully)
    response = client.get("/recommend/10")
    assert response.status_code == 200
    data = response.json()
    assert data["user_id"] == 10
    assert len(data["recommendations"]) > 0
    assert data["recommendations"][0]["explanation"]["reason"] == "Cold Start: Popular Item"

def test_recommendation_with_history():
    # User 1 has interactions
    response = client.get("/recommend/1")
    assert response.status_code == 200
    data = response.json()
    assert data["user_id"] == 1
    assert len(data["recommendations"]) > 0

def test_feedback():
    response = client.post("/feedback", json={
        "user_id": 1,
        "content_id": 5,
        "interaction_type": "like"
    })
    assert response.status_code == 200
    assert response.json() == {"status": "success", "message": "Feedback recorded."}

def test_metrics():
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.json()
    assert "precision_at_5" in data
    assert "recall_at_5" in data
    assert "ndcg_at_5" in data
