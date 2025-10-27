# Configuration for the web crawler

# MongoDB settings
MONGO_URI = 'mongodb://localhost:27017/'
DATABASE_NAME = 'course_db'
COLLECTION_NAME = 'courses'

# Crawler settings - START_URLS now loaded from dynamic_urls.json
# Fallback URLs in case JSON file is missing
FALLBACK_URLS = [
    'https://www.coursera.org/',
    'https://www.edx.org/',
    'https://www.khanacademy.org/'
]
MAX_URLS = 50000
KEYWORDS = ['course', 'learn', 'education', 'tutorial', 'training','crashcourse','bootcamp']  # Keywords to filter similar URLs
AVOID_KEYWORDS = ['news', 'blog', 'shop', 'forum', 'social', 'advertisement', 'privacy', 'terms', 'contact', 'about', 'login', 'signup']  # Keywords to avoid (non-course pages)