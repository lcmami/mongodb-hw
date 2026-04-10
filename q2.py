from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["vaccine_db"]
collection = db["vaccines"]

print("=== 研發國家包含美國的疫苗 ===")

# 用 regex 查詢「包含美國」
result = collection.find({
    "研發國家": {"$regex": "美國"}
})

for doc in result:
    print(doc)