import os
template = """
<html> 
<head> 
    <title>Hoàn trả đơn số {{ order_no }} của {{name}}</title> 
  </head> 
  <body> 
    <h2>Xin lỗi về {{ problem }}</h2> 
    <p> 
      Chúng tôi muốn xin lỗi vì {{ problem }} và chúng tôi
muốn hoàn lại tiền
      số tiền: {{ amount }} để mua {{ product }} mà bạn đã thực hiện thanh toán với chúng tôi 
    </p> 
    <p>Phát hành bởi {{ name_of_company }} về {{ order_no }}</p> 
  </body> 
</html>
"""
os.makedirs("SSS/emails_template/html_template")

os. makedirs("SS5/emails_template/htmltemplate")
with open("SS5/emails_template/html_template/apologize_email.html",'w', encoding = "utf-8") as f:
  f.write(template)
print("save as html file done")

os. makedirs("SS5/emails_template/plain_text")
with open("SS5/ematils_template/plain_text/apologize_email.trt",'w' , encoding = "utf-s") as f:
  f.write (template)
print("save as text file done")