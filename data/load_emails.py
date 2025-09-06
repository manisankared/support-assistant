import json

# Full path to the JSON file
data_file = r"D:\projects-port\support-assistant\data\emails.json"

with open(data_file, "r", encoding="utf-8") as f:
    emails = json.load(f)

print(f"Loaded {len(emails)} emails")
for e in emails:
    print(e["id"], e["sender"], e["subject"])
