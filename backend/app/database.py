from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from pymongo import MongoClient
import redis


# PostgresSQL
SQLALCHEMY_DATABASE_URL = "postgresql://user:pass@postgres:5432/ims"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(bind = engine)

#MongoDB
mongo_client = MongoClient("mongodb://mongo:27017/")
mongo_db = mongo_client["ims"]
signals_collection = mongo_db["signals"]

#redis

redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)