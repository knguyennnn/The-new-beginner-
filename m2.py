import smtplib 
from email.message import EmailMessage

sender = "khangnguyen1404100@gmail.com"
password = "kltuydppwsfqsbfn"
receiver = ["khangnguyen1400@gmail.com","hngo0131@gmail.com"]
msg = EmailMessage()
msg["Subject"] = "giải mã"
msg["From"] = sender
msg["To"] = receiver
msg.set_content("xJDDonkgbMOgIG3hu5l0IGPDonUgdsSDbiBkw6BpLCBi4bqhbiBwaOG6o2kgZ2nhuqNpIHbDoCDEkeG7jWMgaOG6v3QgdOG6pXQgY+G6oyDEkeG7gyBiaeG6v3QgxJHGsOG7o2MgxJFp4buBdSBz4bqvcCBkaeG7hW4gcmE=")
with smtplib. SMTP("smtp.gmail.com", 587) as server:
    server.starttls() 
    server.login(sender, password) 
    server.send_message (msg)
print("Email sent successfully!")