from pymongo import MongoClient
from config import MONGO_URI, DATABASE_NAME, COLLECTION_NAME, KEYWORDS, AVOID_KEYWORDS

def clean_database():
    """
    Cleans the MongoDB database by:
    - Removing documents that don't contain relevant keywords in title/description
    - Removing duplicate URLs
    - Keeping only course-related content
    """
    client = MongoClient(MONGO_URI)
    db = client[DATABASE_NAME]
    collection = db[COLLECTION_NAME]

    # Get all documents
    all_docs = list(collection.find())
    print(f"Total documents before cleaning: {len(all_docs)}")

    # Track seen URLs to remove duplicates
    seen_urls = set()
    relevant_docs = []

    for doc in all_docs:
        url = doc.get('url', '')
        title = (doc.get('title') or '').lower()
        desc = (doc.get('desc') or '').lower()
        
        # Additional filters for quality control
        # Skip if description is truncated (ends with …) or too short
        if desc.endswith('…') or len(desc) < 50:
            continue
        
        # Check if relevant (contains keywords and doesn't contain avoid keywords)
        has_keyword = any(keyword.lower() in title or keyword.lower() in desc for keyword in KEYWORDS)
        has_avoid = any(avoid.lower() in url.lower() or avoid.lower() in title or avoid.lower() in desc for avoid in AVOID_KEYWORDS)
        
        if url not in seen_urls and has_keyword and not has_avoid:
            seen_urls.add(url)
            relevant_docs.append(doc)

    # Clear collection and insert only relevant docs
    collection.delete_many({})
    if relevant_docs:
        collection.insert_many(relevant_docs)

    print(f"Total documents after cleaning: {len(relevant_docs)}")
    print("Database cleaned successfully!")

    client.close()

if __name__ == '__main__':
    clean_database()