from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["vaccine_db"]
collection = db["vaccines"]

# 更新資料
collection.update_many(
    {
        "疫苗名稱": {"$in": ["輝瑞", "莫德納"]},
        "副作用": "頭痛"
    },
    {
        "$set": {"副作用": "頭痛和疲倦"}
    }
)

print("=== 更新後資料 ===")
for doc in collection.find():
    print(doc)