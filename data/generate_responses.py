import json

# Load prioritized emails
with open("filtered_emails.json", "r") as f:
    emails = json.load(f)

# Simple placeholder for AI-generated responses
for email in emails:
    if "urgent" in email.get("subject", "").lower():
        email["response"] = f"Hi {email['sender']}, we are addressing your urgent issue immediately."
    else:
        email["response"] = f"Hi {email['sender']}, thank you for reaching out. We'll get back to you shortly."

# Save responses
with open("emails_with_responses.json", "w") as f:
    json.dump(emails, f, indent=2)

print("AI responses generated for all emails.")
