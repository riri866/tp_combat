import os
import pymongo
from constante import DB_NAME

client = pymongo.MongoClient(os.getenv("MONGO_URL"))

def connect_db():
	db = client["tp_combat"]
	return db

def close_db():
	client.close()