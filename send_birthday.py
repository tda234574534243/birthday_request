import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# === 1. Đọc danh sách nhân viên ===
data = pd.read_excel("employees.xlsx")

# === 2. Lấy ngày hiện tại ===
today = datetime.today().strftime("%m-%d")

# === 3. Cấu hình email gửi đi ===
sender_email = "xxxxxxxxxxxxxxx@gmail.com"
sender_password = "xxxxxxxxxxxxxxxx"  # dùng app password, không dùng mật khẩu thật!

# === 4. Duyệt từng nhân viên ===
for index, row in data.iterrows():
    name = row['Name']
    email = row['Email']
    birthday = pd.to_datetime(row['Birthday']).strftime("%m-%d")

    if birthday == today:
        # === 5. Tạo email ===
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = email
        msg['Subject'] = f"Chúc mừng sinh nhật, {name}! 🎉"

        body = f"""Xin chào {name},  

Chúc bạn có một ngày sinh nhật thật vui vẻ, tràn đầy năng lượng và thành công!  
Cảm ơn bạn đã luôn là một phần quan trọng của tập thể ❤️  

Thân,  
Phòng Nhân sự
"""
        msg.attach(MIMEText(body, 'plain'))

        # === 6. Gửi mail ===
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
            print(f"Đã gửi email chúc mừng sinh nhật đến {name} ({email})")

print("Hoàn tất")
