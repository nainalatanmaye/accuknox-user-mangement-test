import requests

url = "https://opensource-demo.orangehrmlive.com/"

try:
    r = requests.get(url, timeout=5)
    if r.status_code == 200:
        print("✅ Application is UP")
    else:
        print("❌ Application is UP but returned:", r.status_code)
except:
    print("🚨 Application is DOWN or not reachable")
