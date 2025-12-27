import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

sender = input("Email người gửi: ")
password = "kltuydppwsfqsbfn"
receiver = input("Email người nhận: ")

msg = MIMEMultipart()
msg["From"] = sender
msg["To"] = receiver
msg["Subject"] = input("Tiêu đề email: ")

body = input("Nội dung email: ")
msg.attach(MIMEText(body, "plain"))

try:
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)
    print("Email sent successfully!")
except Exception as e:
    print("Error: ", e)
