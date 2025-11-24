# seed_demo.py (run inside backend venv)
import requests
rows = [
    {"date":"2024-06-01","amount":45.2,"merchant":"Cafe Blue","note":"coffee"},
    {"date":"2024-06-03","amount":120.0,"merchant":"SuperMart","note":"groceries"},
    {"date":"2024-06-07","amount":15.0,"merchant":"Uber","note":"ride home"}
]
for r in rows:
    resp = requests.post("http://localhost:8000/api/expenses/", json={**r, "user_id":1})
    print(resp.json())
