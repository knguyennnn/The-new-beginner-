import smtplib
import mysql.connector
import dotenv import load_dotenv 
from email.mime.multipart import MIMEMultipart
from jinja2 import Template
import os
import json

load_dotenv()

SENDER = os.getenv("FROM_EMAIL")
PASSWORD = os.getenv("APP_PASSWORD")
SUBJECT = os.getenv("THÔNG BÁO HOÀN TIỀN - KHANG NGUYÊN")

