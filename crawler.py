import scrapy
import json
from scrapy.crawler import CrawlerProcess
from pymongo import MongoClient
from config import MONGO_URI, DATABASE_NAME, COLLECTION_NAME, FALLBACK_URLS, MAX_URLS, KEYWORDS, AVOID_KEYWORDS

class CourseCrawler(scrapy.Spider):
    name = 'course_crawler'
    
    # Load start URLs from dynamic JSON, fallback to config
    try:
        with open('dynamic_urls.json', 'r') as f:
            data = json.load(f)
            start_urls = data.get('start_urls', FALLBACK_URLS)
    except FileNotFoundError:
        start_urls = FALLBACK_URLS
    
    visited_urls = set()
    collected_urls = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DATABASE_NAME]
        self.collection = self.db[COLLECTION_NAME]

    def parse(self, response):
        # Extract links (find similar by checking for keywords in URL, but avoid non-course pages)
        for link in response.css('a::attr(href)').getall():
            full_url = response.urljoin(link)
            url_lower = full_url.lower()
            
            # Skip if contains avoid keywords
            if any(avoid.lower() in url_lower for avoid in AVOID_KEYWORDS):
                continue
                
            if full_url not in self.visited_urls and any(keyword.lower() in url_lower for keyword in KEYWORDS):
                self.collected_urls.append(full_url)
                self.visited_urls.add(full_url)
                if len(self.collected_urls) < MAX_URLS:
                    yield response.follow(full_url, self.parse)
        
        # Extract course info (e.g., title, description)
        title = response.css('title::text').get()
        desc = response.css('meta[name="description"]::attr(content)').get()
        if title and any(k in title.lower() for k in KEYWORDS):
            self.collection.insert_one({'url': response.url, 'title': title, 'desc': desc})

    def closed(self, reason):
        self.client.close()

if __name__ == '__main__':
    process = CrawlerProcess()
    process.crawl(CourseCrawler)
    process.start()