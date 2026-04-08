import time
from typing import Any
import math

class Cache:
    def __init__(self, ttl_seconds: int = 300):
        self.store = {}
        self.ttl = ttl_seconds

    def get(self, key: str) -> Any:
        if key in self.store:
            data, timestamp = self.store[key]
            if time.time() - timestamp < self.ttl:
                return data
            else:
                del self.store[key]
        return None

    def set(self, key: str, value: Any):
        self.store[key] = (value, time.time())

# Global cache, 5 minutes TTL
cache = Cache(ttl_seconds=300)

def calculate_precision_at_k(actual: list, predicted: list, k: int) -> float:
    if not predicted: return 0.0
    pred_k = predicted[:k]
    relevant_hits = len(set(pred_k).intersection(set(actual)))
    return relevant_hits / len(pred_k)

def calculate_recall_at_k(actual: list, predicted: list, k: int) -> float:
    if not actual: return 0.0
    pred_k = predicted[:k]
    relevant_hits = len(set(pred_k).intersection(set(actual)))
    return relevant_hits / len(actual)

def calculate_ndcg_at_k(actual: list, predicted: list, k: int) -> float:
    if not actual or not predicted: return 0.0
    pred_k = predicted[:k]
    dcg = sum([1.0 / math.log2(i + 2) for i, p in enumerate(pred_k) if p in actual])
    idcg = sum([1.0 / math.log2(i + 2) for i in range(min(len(actual), k))])
    return dcg / idcg if idcg > 0 else 0.0
