# 🎂 Birthday Email Automation

Tự động gửi email chúc mừng sinh nhật cho nhân viên bằng Python.  
Chương trình đọc danh sách nhân viên từ file Excel (`employees.xlsx`) và gửi lời chúc qua Gmail nếu hôm nay là sinh nhật của họ.

---

## 🧰 Yêu cầu hệ thống
- Python **3.10+** (khuyến nghị 3.12 hoặc mới hơn)
- Các thư viện Python:
  - `pandas`
  - `openpyxl`
  - `smtplib` *(có sẵn trong Python)*
  - `email` *(có sẵn trong Python)*

---

## ⚙️ Cài đặt thư viện

Mở terminal (Command Prompt) tại thư mục chứa project và chạy:

```bash
pip install pandas openpyxl
