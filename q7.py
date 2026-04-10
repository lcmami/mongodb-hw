from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["vaccine_db"]
collection = db["vaccines"]

# 刪除所有資料
collection.delete_many({})

print("=== 刪除後資料 ===")

result = collection.find()

found = False
for doc in result:
    found = True
    print(doc)

if not found:
    print("目前沒有任何資料")