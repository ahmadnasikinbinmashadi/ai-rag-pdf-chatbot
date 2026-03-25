# Menggunakan image dasar python versi slim
FROM python:3.13-slim

# Menentukan direktori kerja di dalam container
WORKDIR /app

# Menyalin file requirements dan menginstal library
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin sisa kode aplikasi
COPY . .

# Memberitahu Docker bahwa container mendengarkan pada port 7860
EXPOSE 7860

# Perintah untuk menjalankan aplikasi
CMD ["python", "-m", "app.main"]

# Gunakan ini jika Anda ingin menjalankan aplikasi dengan Gunicorn
# Uncomment the line below and comment the previous CMD line
#CMD ["gunicorn", "--bind", "0.0.0.0:7860", "app.main:app"]

