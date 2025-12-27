import imaplib
import email
from email.header import decode_header
import os
from dotenv import load_dotenv

load_dotenv()

email_address = os.getenv('SENDER_EMAIL')
password = os.getenv('SENDER_PASSWORD')

print("=" * 70)
print("         ĐỌC EMAIL BẰNG IMAPLIB")
print("=" * 70)
print()

# === KẾT NỐI VÀ ĐĂNG NHẬP ===
print("📡 Kết nối đến Gmail...")
mail = imaplib.IMAP4_SSL('imap.gmail.com')
mail.login(email_address, password)
print("✓ Đăng nhập thành công!\n")

# === CHỌN MAILBOX VÀ TÌM EMAIL ===
mail.select("INBOX")
status, message_ids = mail.search(None, 'ALL')  # 'ALL', 'UNSEEN', 'FROM "abc@gmail.com"'
email_ids = message_ids[0].split()

# Lấy 5 email mới nhất
latest_emails = email_ids[-5:][::-1]
print(f"📬 Tìm thấy {len(latest_emails)} email mới nhất\n")
print("=" * 70)

# === ĐỌC TỪNG EMAIL ===
for i, email_id in enumerate(latest_emails, 1):
    print(f"\n📧 EMAIL #{i}")
    print("-" * 70)
    
    # Lấy email
    status, msg_data = mail.fetch(email_id, '(RFC822)')
    msg = email.message_from_bytes(msg_data[0][1])
    
    # Header
    subject = msg.get('Subject', 'No Subject')
    if subject:
        decoded = decode_header(subject)[0]
        if isinstance(decoded[0], bytes):
            subject = decoded[0].decode(decoded[1] or 'utf-8')
    
    print(f"Từ:      {msg.get('From')}")
    print(f"Tiêu đề: {subject}")
    print(f"Ngày:    {msg.get('Date')}")
    
    # Body
    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                break
    else:
        body = msg.get_payload(decode=True).decode('utf-8', errors='ignore')
    
    # Hiển thị 150 ký tự đầu
    preview = body[:150].replace('\n', ' ').strip()
    if len(body) > 150:
        preview += "..."
    print(f"\nNội dung: {preview}")
    
    # Attachments
    if msg.is_multipart():
        attachments = [part.get_filename() for part in msg.walk() 
                       if part.get_content_disposition() == "attachment" and part.get_filename()]
        if attachments:
            print(f"\n📎 Đính kèm: {', '.join(attachments)}")
    
    print("-" * 70)

# === ĐÓNG KẾT NỐI ===
mail.close()
mail.logout()
print("\n✓ Đã đóng kết nối\n")

# === TIÊU CHÍ TÌM KIẾM ===
print("=" * 70)
print("CÁC CÁCH TÌM KIẾM:")
print("-" * 70)
print("mail.search(None, 'ALL')           # Tất cả")
print("mail.search(None, 'UNSEEN')        # Chưa đọc")
print("mail.search(None, 'FROM \"abc@gmail.com\"')  # Từ người gửi")
print("mail.search(None, 'SUBJECT \"test\"')       # Subject có từ")
print("mail.search(None, 'SINCE \"01-Jan-2024\"')  # Từ ngày")
print("=" * 70)

