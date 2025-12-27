import mysql.connector 
from dotenv import load_dotenv 
import os 
 
# loading the environment variables 
load_dotenv() 
 
# connecting to the database with the credential 
mydb = mysql.connector.connect( 
  host="localhost", 
  user=os.getenv("MYSQL_USERNAME"), 
  password=os.getenv("MYSQL_PASSWORD"), 
  database='test', 
  
) 
 
sql_cursor = mydb.cursor() 
 
 
# Define the template 
template = """ 

<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Hoàn trả đơn số {{ order_no }}</title>
  <style>
    body { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 0; }
    .email-container { max-width: 600px; margin: 40px auto; background-color: #ffffff; border-radius: 8px; box-shadow: 0 4px 10px rgba(0,0,0,0.05); overflow: hidden; }
    .header { background-color: #ff6b6b; color: #ffffff; padding: 30px; text-align: center; }
    .header h1 { margin: 0; font-size: 24px; font-weight: 600; }
    .content { padding: 30px; color: #333333; line-height: 1.6; }
    .refund-box { background-color: #f9f9f9; border: 1px dashed #cccccc; border-radius: 6px; padding: 20px; text-align: center; margin: 20px 0; }
    .amount { font-size: 32px; font-weight: bold; color: #27ae60; margin: 10px 0; display: block; }
    .footer { background-color: #f4f4f4; padding: 20px; text-align: center; font-size: 12px; color: #888888; }
  </style>
</head>
<body>
  <div class="email-container">
    <div class="header">
      <h1>Thông báo Hoàn tiền</h1>
    </div>

    <div class="content">
      <p>Xin chào <strong>{{ name }}</strong>,</p>
      
      <p>Chúng tôi chân thành xin lỗi về sự cố: <strong>{{ problem }}</strong> liên quan đến đơn hàng <strong>#{{ order_no }}</strong>.</p>
      
      <p>Tại <strong>{{ name_of_company }}</strong>, trải nghiệm của bạn là ưu tiên hàng đầu. Vì vậy, chúng tôi đã tiến hành thủ tục hoàn tiền cho sản phẩm <strong>{{ product }}</strong> mà bạn đã mua.</p>

      <div class="refund-box">
        <span>Số tiền hoàn lại:</span>
        <span class="amount">{{ amount }}</span>
      </div>

      <p>Số tiền này sẽ sớm được ghi có vào phương thức thanh toán ban đầu của bạn trong vài ngày làm việc tới.</p>
      
      <p>Một lần nữa, xin lỗi bạn vì sự bất tiện này.</p>
    </div>

    <div class="footer">
      <p>Phát hành bởi {{ name_of_company }}</p>
      <p>Đơn hàng số: {{ order_no }}</p>
    </div>
  </div>
</body>
</html>

""" 
# table name 
table = "mau_template" 
 
# creating a function to store the templates in the table 
def insert_template(template_subject, template_html): 
    # Use the `sql` module to safely insert the values into the SQL query 
    query = f"INSERT INTO {table} (subject, html_content) VALUES (%s, %s)" 
    sql_cursor.execute(query, (template_subject, template_html)) 
    mydb.commit()
print("data inserted into table") 
# inserting the template in the table 
insert_template("Apologizing letter and refund", template)
