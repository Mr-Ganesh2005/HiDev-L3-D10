import sqlite3
from database import init_db

def seed_data():
    init_db()
    conn = sqlite3.connect("recommender.db")
    cursor = conn.cursor()
    
    # 10 users
    users = [(i, f"user_{i}") for i in range(1, 11)]
    cursor.executemany("INSERT OR IGNORE INTO users (user_id, username) VALUES (?, ?)", users)
    
    # 20 contents
    tags = ["python", "data_science", "machine_learning", "web", "fastapi", "react", "database"]
    contents = [
        (1, "Python Basics", "article", "python"),
        (2, "Intro to ML", "video", "python,machine_learning"),
        (3, "FastAPI for Beginners", "article", "python,fastapi,web"),
        (4, "React Hooks", "video", "react,web"),
        (5, "SQLite vs PostgreSQL", "article", "database"),
        (6, "Advanced Data Science", "video", "python,data_science,machine_learning"),
        (7, "Build an API", "article", "python,fastapi,database"),
        (8, "React State Management", "article", "react,web"),
        (9, "Understanding Indexes", "video", "database"),
        (10, "Python Decorators", "article", "python"),
        (11, "Deep Learning 101", "video", "machine_learning"),
        (12, "Web Security", "article", "web"),
        (13, "FastAPI Dependencies", "video", "fastapi,web"),
        (14, "React Router", "article", "react"),
        (15, "Normalization in SQL", "article", "database"),
        (16, "Data Visualization", "video", "python,data_science"),
        (17, "Async Python", "article", "python"),
        (18, "Next.js intro", "video", "react,web"),
        (19, "NoSQL vs SQL", "article", "database"),
        (20, "Deploying ML Models", "video", "machine_learning,web")
    ]
    cursor.executemany("INSERT OR IGNORE INTO content (content_id, title, type, tags) VALUES (?, ?, ?, ?)", contents)
    
    # Sample interactions
    interactions = [
        (1, 1, "view"), (1, 3, "like"), (1, 7, "view"), 
        (2, 4, "view"), (2, 8, "like"), (2, 14, "view")
    ]
    # In sqlite, auto increment doesn't require explicit insertion if left out, but we provide it or leave interaction_id out
    # Actually our insert statement doesn't specify interaction_id so it will auto increment
    cursor.executemany("INSERT INTO interactions (user_id, content_id, interaction_type) VALUES (?, ?, ?)", interactions)
    
    conn.commit()
    conn.close()
    print("Database seeded with 10 users, 20 content items, and sample interactions.")

if __name__ == "__main__":
    seed_data()
