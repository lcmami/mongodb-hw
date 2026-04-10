from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
print("連線成功")
