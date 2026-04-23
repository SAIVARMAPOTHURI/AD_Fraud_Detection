import requests
import random
import time
from datetime import datetime

URL = "http://127.0.0.1:5000/ad-click"

FRAUD_IP = "45.67.123.89"

ADS_PATTERN = [
    {"app": 1, "channel": 1},
    {"app": 1, "channel": 1},
    {"app": 2, "channel": 3},
]

def send_click():
    ad = random.choice(ADS_PATTERN)

    payload = {
        "app": ad["app"],
        "channel": ad["channel"],
        "device": "Mobile",
        "os": "Android",
        "click_time": datetime.utcnow().isoformat()
    }

    headers = {
        "Content-Type": "application/json",
        "X-Forwarded-For": FRAUD_IP
    }

    response = requests.post(URL, json=payload, headers=headers)
    print(response.json())


# 🔁 Controlled clicks (NO burst)
for i in range(3):
    send_click()
    # Ensure we NEVER cross burst threshold
    time.sleep(random.uniform(2, 4))  # safe delay