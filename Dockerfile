# 1. Sử dụng image Python 3.10 chính thức (bản slim để nhẹ hơn)
FROM python:3.10-slim

# 2. Thiết lập thư mục làm việc trong container
WORKDIR /app

# 3. Cài đặt các thư viện hệ thống cần thiết (thường dùng cho OpenCV hoặc xử lý dữ liệu)
RUN apt-get update && apt-get install -y \
    build-essential \
    libgl1 \
    libglib2.0-0 \
    libmagic-dev \
    poppler-utils \
    tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

# 4. Sao chép file requirements vào container trước
# (Làm bước này riêng để tận dụng Docker Cache, giúp build nhanh hơn ở các lần sau)
COPY requirements.txt .

# 5. Cài đặt các thư viện Python
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# 6. Sao chép toàn bộ mã nguồn vào thư mục /app
COPY . .

# 7. Lệnh mặc định khi chạy container (có thể thay đổi tùy dự án)
CMD ["python"]