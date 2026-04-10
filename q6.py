from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["vaccine_db"]
collection = db["vaccines"]

print("=== 依價格由小到大排序 ===")

result = collection.find().sort("每劑價格", 1)

for doc in result:
    print(doc)