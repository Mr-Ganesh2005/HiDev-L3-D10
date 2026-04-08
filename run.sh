#!/bin/bash
echo "Setting up Recommendation System API..."
python3 -m venv venv
source venv/bin/activate
echo "Installing requirements..."
pip install -r requirements.txt
echo "Seeding database..."
python seed.py
echo "Starting FastAPI server..."
uvicorn app:app --reload
