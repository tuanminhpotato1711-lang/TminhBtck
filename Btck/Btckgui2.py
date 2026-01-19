import smtplib
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
import json
from jinja2 import Template
load_dotenv()
template_str = open("emails_template/html_template/btck4.html", encoding="utf-8").read()
template = Template(template_str)
def load_user(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        print("Không có file JSON")
        return []
receiver_list = load_user("data_hs.json")
sender = os.getenv('EMAIL')
password = os.getenv('PASSWORD')
subject = 'BÁO CÁO ĐIỂM'
if receiver_list:
    for load_data in receiver_list:
        email_html_content = template.render(**load_data)
        receiver_email = load_data.get("email")
        if not receiver_email:
            print("Bỏ qua: thiếu email")
            continue
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = sender
        msg['To'] = receiver_email
        part_html = MIMEText(email_html_content, 'html', 'utf-8')
        msg.attach(part_html)
        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(sender, password)
                server.sendmail(sender, receiver_email, msg.as_string())
            print(f"Đã gửi thành công:{receiver_email}")
        except Exception as e:
            print(f"Lỗi gửi email cho:{receiver_email}: {e}")
else:
    print("Không có dữ liệu")