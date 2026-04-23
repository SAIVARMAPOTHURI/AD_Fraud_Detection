import requests
import random
import time
from datetime import datetime

URL = "http://127.0.0.1:5000/ad-click"

# Sample ads (match your DB values)
ADS = [
    {"app": 1, "channel": 1},
    {"app": 2, "channel": 3},
    {"app": 3, "channel": 2},
]

DEVICES = ["Mobile", "Desktop", "Tablet"]
OS_LIST = ["Android", "Windows", "iOS", "MacOS", "Linux"]

def random_ip():
    return ".".join(str(random.randint(0, 255)) for _ in range(4))

def send_click():
    ad = random.choice(ADS)

    payload = {
        "app": ad["app"],
        "channel": ad["channel"],
        "device": random.choice(DEVICES),
        "os": random.choice(OS_LIST),
        "click_time": datetime.utcnow().isoformat()
    }

    headers = {
        "Content-Type": "application/json",
        "X-Forwarded-For": random_ip()
    }

    try:
        response = requests.post(URL, json=payload, headers=headers)
        print(f"Status: {response.status_code} | Response: {response.json()}")
    except Exception as e:
        print("Error:", e)


# 🔁 Run multiple clicks
for i in range(10):   # change number of clicks
    send_click()
    time.sleep(random.uniform(0.2, 1.5))  # random delay (important for realism)