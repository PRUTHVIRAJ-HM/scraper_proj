from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['course_db']
collection = db['courses']

# Print all documents
print("Courses in database:")
for doc in collection.find():
    print(doc)

# Print count
print(f"\nTotal courses collected: {collection.count_documents({})}")

client.close()