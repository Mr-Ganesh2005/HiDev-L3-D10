# Production Recommendation System API

A lightweight, minimal, and production-ready recommendation system microservice.

## 1. Project Overview

This API provides customized content recommendations to users based on their interacted history. 

Core components:
- **SQLite Database**: Lightweight data storage (users, content, interactions, skills).
- **Recommendation Engine**: Implements Jaccard Similarity (tag-based) and Cosine Similarity (vector-based), and candidate generation with hybrid scoring combining similarity and popularity.
- **FastAPI**: High-performance RESTful API.
- **In-Memory Caching**: Speeds up repeated requests (5-min TTL).
- **Explanation Generation**: Transparency in why content is recommended.

## 2. How to Run (3 Steps)

### MacOS / Linux
1. Open terminal and navigate to this folder.
2. Run the shell script:
   ```bash
   bash run.sh
   ```
3. Open `http://localhost:8000` or `http://localhost:8000/docs` in your browser.

### Windows
1. Open Command Prompt or PowerShell and navigate to this folder.
2. Run the batch script:
   ```cmd
   run.bat
   ```
3. Open `http://localhost:8000` or `http://localhost:8000/docs` in your browser.

## 3. API Endpoints

- `GET /` : General welcome message.
- `GET /health` : Health check endpoint.
- `GET /recommend/{user_id}` : Get top-5 item recommendations with explanations.
- `POST /feedback` : Send user feedback/interactions (click, view, like).
- `GET /metrics` : Evaluation metrics (precision@5, recall@5, ndcg@5).

## 4. Run Tests

To run unit tests (using pytest):
```bash
source venv/bin/activate  # On MacOS/Linux
# venv\Scripts\activate   # On Windows
pytest test_app.py
```


