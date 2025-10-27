# Web Crawler for Course Data

This project is a web crawler built with Python using Scrapy to collect course-related URLs and data from the web, starting from 3-5 initial URLs and aiming for at least 5000 similar URLs.

## Features
- Crawls websites starting from specified URLs
- Filters and collects URLs containing course-related keywords
- Extracts course information (title, description)
- Stores data in MongoDB
- Uses similarity detection to find related sites

## Requirements
- Python 3.8+
- MongoDB (local or Atlas)
- Dependencies listed in requirements.txt

## Installation
1. Clone or download the project
2. Install dependencies: `pip install -r requirements.txt`
3. Install MongoDB:
   - Download and install MongoDB from mongodb.com
   - Create data directory: `mkdir C:\data\db`
   - Start MongoDB: `mongod --dbpath "C:\data\db"`
   - Alternatively, use MongoDB Atlas for cloud hosting

## Running the Project

### Quick Start (Single Run)
1. Update `config.py` with your desired starting URLs
2. Run the crawler: `C:/Python313/python.exe crawler.py`
3. View collected data: `C:/Python313/python.exe view_db.py`

### Continuous Crawling (Recommended)
For discovering 5000+ URLs automatically:
1. Start MongoDB server (if not already running)
2. Run the continuous crawler: `C:/Python313/python.exe continuous_run.py`
3. The crawler will:
   - Run the spider to collect course data
   - Automatically update `dynamic_urls.json` with newly discovered platforms
   - Repeat the process every 30 seconds
4. Monitor progress: `C:/Python313/python.exe view_db.py`
5. Stop manually when you have enough data (Ctrl+C or close terminal)

### Viewing and Managing Data
- **View all collected courses**: `python view_db.py`
- **Access MongoDB directly**: Use `mongosh` or MongoDB Compass
- **Database details**:
  - Database: `course_db`
  - Collection: `courses`
  - Location: `mongodb://localhost:27017/`

## Help Center

### Core Commands
- **Run single crawler**: `C:/Python313/python.exe crawler.py`
- **Run continuous crawler**: `C:/Python313/python.exe continuous_run.py`
- **View database**: `C:/Python313/python.exe view_db.py`
- **Clean database**: `C:/Python313/python.exe clean_db.py`
- **Update dynamic URLs**: `C:/Python313/python.exe update_config.py`

### Database Management
- **Connect to MongoDB shell**: `mongosh`
- **Use database**: `use course_db`
- **View all courses**: `db.courses.find().pretty()`
- **Count documents**: `db.courses.countDocuments()`

### System Monitoring
- **Check dynamic URLs count**: `C:/Python313/python.exe -c "import json; data = json.load(open('dynamic_urls.json')); print('URLs:', len(data['start_urls']))"`
- **Check MongoDB connection**: `C:/Python313/python.exe -c "from pymongo import MongoClient; client = MongoClient('mongodb://localhost:27017/'); print('Connected:', client.server_info()['version'])"`
- **Check Python environment**: `C:/Python313/python.exe --version`

### Troubleshooting
- **Test imports**: `C:/Python313/python.exe -c "import scrapy, pymongo, json; print('All imports OK')"`
- **Check MongoDB status**: `mongod --version`
- **View crawler logs**: Check terminal output during crawling
- **Reset dynamic URLs**: Delete `dynamic_urls.json` and run `C:/Python313/python.exe update_config.py`

### File Locations
- **Configuration**: `config.py`
- **Dynamic URLs**: `dynamic_urls.json`
- **Database**: `mongodb://localhost:27017/course_db/courses`
- **Logs**: Terminal output

## Usage
1. Update `config.py` with your starting URLs
2. Run the crawler: `python crawler.py`
3. Data will be stored in MongoDB collection 'courses'

## Configuration
Edit `config.py` to customize:
- MongoDB connection
- Starting URLs
- Keywords for filtering
- Maximum URLs to collect

## Legal Note
Respect website terms of service and robots.txt files. Use responsibly.