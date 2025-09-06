import requests

BASE = "http://127.0.0.1:8000"

# 1. Get all emails
res = requests.get(f"{BASE}/emails")
emails = res.json()

# 2. Draft replies for pending emails
for e in emails:
    if e["status"] == "pending":
        draft_res = requests.post(f"{BASE}/emails/{e['id']}/draft")
        print(f"Drafted for: {draft_res.json()['sender']}")

# 3. Show updated stats
stats = requests.get(f"{BASE}/stats").json()
print("Updated Stats:")
for k,v in stats.items():
    print(f"{k}: {v}")
