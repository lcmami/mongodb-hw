from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["vaccine_db"]
collection = db["vaccines"]

print("=== 每劑價格大於 500 的疫苗 ===")

result = collection.find({
    "每劑價格": {"$gt": 500}
})

for doc in result:
    print(doc)