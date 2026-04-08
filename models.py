from pydantic import BaseModel
from typing import List, Optional

class RecommendationRequest(BaseModel):
    user_id: int
    n: int = 5

class Explanation(BaseModel):
    reason: str
    weight: float

class RecommendationItem(BaseModel):
    content_id: int
    score: float
    explanation: Optional[Explanation] = None

class RecommendationResponse(BaseModel):
    user_id: int
    recommendations: List[RecommendationItem]
    time_taken_ms: float
    cached: bool

class Feedback(BaseModel):
    user_id: int
    content_id: int
    interaction_type: str

class MetricsResponse(BaseModel):
    precision_at_5: float
    recall_at_5: float
    ndcg_at_5: float
