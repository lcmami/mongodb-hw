from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["vaccine_db"]
collection = db["vaccines"]

# 新增資料
new_data = {
    "_id": 5,
    "疫苗名稱": "聯亞",
    "研發國家": "台灣",
    "保護率": "未知",
    "副作用": "未知",
    "每劑價格": 750
}

collection.insert_one(new_data)

print("=== 新增後所有資料 ===")
for doc in collection.find():
    print(doc)