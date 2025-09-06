import requests

BASE = "http://127.0.0.1:8000"  # Make sure this matches your running API

res = requests.get(f"{BASE}/emails")
emails = res.json()

count = 0
for e in emails:
    if e.get("status") == "drafted":  # must match exactly
        r = requests.post(f"{BASE}/emails/{e['id']}/send")
        if r.status_code == 200:
            count += 1
            print(f"Sent: {e['sender']} - {e['subject']}")

print(f"Total emails sent: {count}")
