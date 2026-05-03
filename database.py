from pymongo import MongoClient

def get_db():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["user_management"]
    collection = db["users"]

    # Index unique pour téléphone
    collection.create_index("phone", unique=True)

    return collection