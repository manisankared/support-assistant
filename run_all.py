import requests
import time

BASE = "http://127.0.0.1:8000"  # Your API URL

def draft_new_emails():
    res = requests.get(f"{BASE}/emails")
    emails = res.json()
    drafted_count = 0

    for e in emails:
        # Only draft emails that are pending and not already drafted/sent
        if e.get("status") == "pending":
            r = requests.post(f"{BASE}/emails/{e['id']}/draft")
            if r.status_code == 200:
                drafted_count += 1
                print(f"Drafted: {e['sender']} - {e['subject']}")
                log_action("drafted", e)
    print(f"Total drafted: {drafted_count}")

def send_pending_emails():
    res = requests.get(f"{BASE}/emails")
    emails = res.json()

    # Urgent emails first
    emails.sort(key=lambda x: not x.get("urgent", False))

    sent_count = 0
    for e in emails:
        if e.get("status") == "drafted":
            success = False
            for attempt in range(3):  # Retry 3 times if fail
                try:
                    r = requests.post(f"{BASE}/emails/{e['id']}/send")
                    if r.status_code == 200:
                        sent_count += 1
                        success = True
                        print(f"Sent: {e['sender']} - {e['subject']}")
                        log_action("sent", e)
                        break
                except Exception as ex:
                    print(f"Error sending {e['id']} (Attempt {attempt+1}): {ex}")
                    time.sleep(1)
            if not success:
                print(f"Failed to send email {e['id']} after 3 attempts")
    print(f"Total emails sent: {sent_count}")

def log_action(action, email):
    with open("email_log.txt", "a") as f:
        f.write(f"{action.upper()}: {email['id']} - {email['sender']} - {email['subject']}\n")

if __name__ == "__main__":
    print("Drafting new emails...")
    draft_new_emails()
    print("Sending drafted emails...")
    send_pending_emails()
    
    # Optional: final stats
    stats = requests.get(f"{BASE}/stats").json()
    print("\nCurrent Stats:")
    print(stats)
