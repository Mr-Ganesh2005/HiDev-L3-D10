import math
from typing import List, Dict, Any
from database import fetch_user_history, fetch_all_content, get_db

def jaccard_similarity(list1: List[str], list2: List[str]) -> float:
    set1, set2 = set(list1), set(list2)
    intersection = len(set1.intersection(set2))
    union = len(set1.union(set2))
    return intersection / union if union > 0 else 0.0

def cosine_similarity(v1: Dict[str, float], v2: Dict[str, float]) -> float:
    intersection = set(v1.keys()) & set(v2.keys())
    if not intersection:
        return 0.0
    numerator = sum([v1[x] * v2[x] for x in intersection])
    sum1 = sum([v1[x]**2 for x in v1.keys()])
    sum2 = sum([v2[x]**2 for x in v2.keys()])
    denominator = math.sqrt(sum1) * math.sqrt(sum2)
    return numerator / denominator if denominator > 0 else 0.0

def get_content_popularity(content_id: int) -> int:
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM interactions WHERE content_id = ?", (content_id,))
        count = cursor.fetchone()
        return count[0] if count else 0

def generate_recommendations(user_id: int, n: int = 5) -> List[Dict[str, Any]]:
    history = fetch_user_history(user_id)
    all_content = fetch_all_content()
    
    # Cold start handling
    if not history:
        for c in all_content:
            c['popularity'] = get_content_popularity(c['content_id'])
        sorted_content = sorted(all_content, key=lambda x: x['popularity'], reverse=True)
        return [{
            "content_id": c["content_id"],
            "score": 1.0,
            "explanation": {"reason": "Cold Start: Popular item", "weight": 1.0}
        } for c in sorted_content[:n]]
        
    interacted_ids = {h["content_id"] for h in history}
    interacted_content = [c for c in all_content if c["content_id"] in interacted_ids]
    candidate_content = [c for c in all_content if c["content_id"] not in interacted_ids]
    
    user_tags = []
    user_vector = {}
    for c in interacted_content:
        tags = c["tags"].split(",")
        user_tags.extend(tags)
        for t in tags:
            user_vector[t] = user_vector.get(t, 0) + 1.0
            
    scored_candidates = []
    for candidate in candidate_content:
        candidate_tags = candidate["tags"].split(",")
        cand_vector = {t: 1.0 for t in candidate_tags}
        
        jaccard_score = jaccard_similarity(user_tags, candidate_tags)
        cosine_score = cosine_similarity(user_vector, cand_vector)
        
        popularity = get_content_popularity(candidate["content_id"])
        popularity_normalized = min(popularity / 10.0, 1.0) # Assume 10 interactions is highly popular max scale
        
        # Hybrid Scoring
        final_score = (jaccard_score * 0.4) + (cosine_score * 0.4) + (popularity_normalized * 0.2)
        
        if final_score > 0:
            scored_candidates.append({
                "content_id": candidate["content_id"],
                "score": round(final_score, 4),
                "explanation": {
                    "reason": f"Matches your interest in {', '.join(candidate_tags[:2])}",
                    "weight": round(final_score, 4)
                }
            })
            
    scored_candidates.sort(key=lambda x: x["score"], reverse=True)
    return scored_candidates[:n]
