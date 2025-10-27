import json
from pymongo import MongoClient
from config import MONGO_URI, DATABASE_NAME, COLLECTION_NAME

def update_start_urls():
    client = MongoClient(MONGO_URI)
    db = client[DATABASE_NAME]
    collection = db[COLLECTION_NAME]
    
    # Load current dynamic URLs
    try:
        with open('dynamic_urls.json', 'r') as f:
            data = json.load(f)
            current_urls = data.get('start_urls', [])
    except FileNotFoundError:
        current_urls = []
    
    # Get all unique domains from collected URLs
    all_urls = collection.distinct('url')
    new_domains = set()
    
    for url in all_urls:
        if url:
            domain = url.split('/')[2] if '//' in url else url
            new_domains.add(f'https://{domain}/')
    
    # Add new domains if not already present
    updated_urls = current_urls.copy()
    for domain in new_domains:
        if domain not in updated_urls:
            updated_urls.append(domain)
    
    # Save updated URLs to JSON
    data = {'start_urls': updated_urls}
    with open('dynamic_urls.json', 'w') as f:
        json.dump(data, f, indent=4)
    
    print(f"Updated dynamic_urls.json with {len(updated_urls)} URLs")
    client.close()

if __name__ == '__main__':
    update_start_urls()