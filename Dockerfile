FROM python:3.11-slim

# 1. Cài đặt các gói hệ thống
# Thêm x11-xserver-utils để hỗ trợ debug hiển thị nếu cần
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-vie \
    poppler-utils \
    python3-tk \
    tk-dev \
    x11-xserver-utils \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 2. Cài thư viện Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# 4. Lệnh chạy
CMD ["python", "App_Launcher.py"]