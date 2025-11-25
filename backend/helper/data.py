# seed_demo.py
import requests

rows = [
    {"date":"2024-06-01","amount":45.2,"merchant":"Cafe Blue","note":"coffee"},
    {"date":"2024-06-03","amount":120.0,"merchant":"SuperMart","note":"groceries"},
    {"date":"2024-06-07","amount":15.0,"merchant":"Uber","note":"ride home"}
]

for r in rows:
    resp = requests.post("http://localhost:8000/api/expenses/", json={**r, "user_id":1})
    print("Status:", resp.status_code)
    print("Raw:", resp.text)

    try:
        print("JSON:", resp.json())
    except Exception:
        print("Response is not JSON")
