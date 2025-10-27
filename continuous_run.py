import subprocess
import time

while True:
    print("Running crawler...")
    result = subprocess.run(['C:/Python313/python.exe', 'crawler.py'])
    if result.returncode != 0:
        print("Crawler failed, stopping")
        break

    print("Updating config with new URLs...")
    subprocess.run(['C:/Python313/python.exe', 'update_config.py'])

    print("Waiting 30 seconds before next run...")
    time.sleep(30)