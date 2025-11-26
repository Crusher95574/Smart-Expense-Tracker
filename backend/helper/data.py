import requests
import random
from datetime import date, timedelta

URL = "http://localhost:8000/api/expenses/"

categories = ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Health"]
merchants = ["Amazon", "Flipkart", "Uber", "Zomato", "Swiggy", "Netflix", "Apollo Pharmacy", "Big Bazaar"]
notes = ["lunch", "cab ride", "movie", "groceries", "medicine", "snacks", "subscription"]

start_date = date(2024, 6, 1)

rows = []

for i in range(50):
    row = {
        "user_id": 1,
        "date": (start_date + timedelta(days=i * 5)).isoformat(),  # spread across months
        "amount": round(random.uniform(50, 1500), 2),
        "currency": "INR",
        "category": random.choice(categories),
        "merchant": random.choice(merchants),
        "note": random.choice(notes)
    }
    rows.append(row)

for r in rows:
    resp = requests.post(URL, json=r)
    print("Status:", resp.status_code)
    print("Response:", resp.text)
