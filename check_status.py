import requests

BASE = "http://127.0.0.1:8000"  # Your API base URL

res = requests.get(f"{BASE}/emails")  # Fetch all emails
emails = res.json()

# Print ID, sender, and status for each email
for e in emails:
    print(e['id'], e['sender'], e.get('status'))
