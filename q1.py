from pymongo import MongoClient

# 連線 MongoDB
client = MongoClient("mongodb://localhost:27017/")

# 建立資料庫與集合
db = client["vaccine_db"]
collection = db["vaccines"]

# 清空舊資料（避免重複）
collection.delete_many({})

# 插入資料
data = [
    {
        "_id": 1,
        "疫苗名稱": "輝瑞",
        "研發國家": "美國和德國",
        "保護率": "95%",
        "副作用": "頭痛",
        "每劑價格": 538
    },
    {
        "_id": 2,
        "疫苗名稱": "莫德納",
        "研發國家": "美國",
        "保護率": "94%",
        "副作用": "頭痛",
        "每劑價格": 416
    },
    {
        "_id": 3,
        "疫苗名稱": "AZ",
        "研發國家": "英國和瑞典",
        "保護率": "70%",
        "副作用": "接種處痠痛",
        "每劑價格": 111
    },
    {
        "_id": 4,
        "疫苗名稱": "高端",
        "研發國家": "台灣",
        "保護率": "未知",
        "副作用": "未知",
        "每劑價格": 810
    }
]

collection.insert_many(data)

# 顯示所有資料
print("=== 所有資料 ===")
for doc in collection.find():
    print(doc)