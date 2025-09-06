import json

# Load filtered emails
with open("filtered_emails.json", "r") as f:
    emails = json.load(f)

# Define urgent keywords
urgent_keywords = ["immediately", "critical", "cannot access", "down", "urgent"]

# Function to assign priority
def get_priority(email):
    subject_body = (email["subject"] + " " + email["body"]).lower()
    for word in urgent_keywords:
        if word in subject_body:
            return "Urgent"
    return "Normal"

# Assign priority to each email
for email in emails:
    email["priority"] = get_priority(email)

# Sort emails: Urgent first
emails.sort(key=lambda x: x["priority"] == "Normal")

# Save prioritized emails (optional)
with open("prioritized_emails.json", "w") as f:
    json.dump(emails, f, indent=2)

# Print emails with priority
for e in emails:
    print(f"{e['id']} | {e['sender']} | {e['subject']} | Priority: {e['priority']}")
