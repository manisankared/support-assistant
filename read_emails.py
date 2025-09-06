import imapclient
import pyzmail

EMAIL = 'manixsankar@gmail.com'
PASSWORD = 'your_app_password'  # Use Gmail App Password, not your regular password

# Connect to Gmail IMAP server
imap_server = imapclient.IMAPClient('imap.gmail.com', ssl=True)
imap_server.login(EMAIL, PASSWORD)
imap_server.select_folder('INBOX', readonly=True)

# Search for all emails
UIDs = imap_server.search(['ALL'])

# Fetch emails
raw_messages = imap_server.fetch(UIDs, ['BODY[]', 'FLAGS'])
for uid, message_data in raw_messages.items():
    message = pyzmail.PyzMessage.factory(message_data[b'BODY[]'])
    print('From:', message.get_addresses('from'))
    print('Subject:', message.get_subject())
    print('Body:', message.text_part.get_payload().decode(message.text_part.charset) if message.text_part else '')
    print('-'*50)

imap_server.logout()
