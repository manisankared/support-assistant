import json

# Load emails
with open("emails.json", "r") as f:
    emails = json.load(f)

# Define filter keywords
keywords = ["support", "query", "request", "help"]

# Filter emails
filtered_emails = [
    email for email in emails
    if any(keyword.lower() in email["subject"].lower() for keyword in keywords)
]

# Display filtered emails
for email in filtered_emails:
    print(email["id"], email["sender"], email["subject"])

# Save filtered emails
with open("filtered_emails.json", "w") as f:
    json.dump(filtered_emails, f, indent=2)

