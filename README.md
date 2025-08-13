# asesmen_ciheul_elibrary_no2

Repository ini merupakan hasil asesmen yang dikembangkan untuk PT. Ciheul Teknologi Indonesia. Proyek ini dibangun menggunakan Python (Django) dengan komponen frontend berupa HTML, CSS, dan asset statis.

## Daftar Isi

- [Tentang Proyek](#tentang-proyek)  
- [Fitur](#fitur)  
- [Struktur Direktori](#struktur-direktori)  
- [Instalasi & Persiapan](#instalasi--persiapan)  
- [Cara Instalasi Pytesseract](#cara-instalasi-pytesseract)  
- [Penggunaan](#penggunaan)  
- [Teknologi](#teknologi)  
- [Kontribusi](#kontribusi)  
- [Lisensi](#lisensi)  

## Tentang Proyek

Aplikasi **e-Library** sederhana berbasis web yang memungkinkan pengguna untuk mengelola koleksi buku digital, menampilkan detail buku, dan mengatur data pengguna. Proyek ini dibuat sebagai bagian dari asesmen yang diberikan oleh PT. Ciheul Teknologi Indonesia.

## Fitur

- Autentikasi pengguna (login/logout/registrasi)  
- Dashboard admin untuk mengelola buku (tambah, edit, hapus)  
- Upload dan penyimpanan file buku (PDF atau format lain)  
- Tampilan daftar buku dan detail buku  
- Profil pengguna  
- Desain responsif untuk desktop dan mobile

## Struktur Direktori

```
/
├── app/              # Modul utama backend
├── auth/             # Modul autentikasi
├── elibrary/         # Modul e-Library (manajemen buku)
├── profil/           # Modul profil pengguna
├── static/           # Aset statis (CSS, JS, gambar, dsb.)
├── templates/        # Template HTML
├── manage.py         # File entry-point (untuk Django)
├── requirements.txt  # Daftar dependensi Python
├── README.md
└── .gitignore
```

## Instalasi & Persiapan

### Persyaratan

- Python 3.x  
- Virtual environment (direkomendasikan)  
- pip (Python package installer)

### Langkah Instalasi

```bash
# Clone repository
git clone https://github.com/mrkhoirul/asesmen_ciheul_elibrary_no2.git
cd asesmen_ciheul_elibrary_no2

# (Opsional) Buat virtual environment
python -m venv venv
# Aktifkan environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Instal dependensi
pip install -r requirements.txt
```

## Cara Instalasi Pytesseract

`pytesseract` adalah wrapper Python untuk **Tesseract-OCR**, yang digunakan untuk membaca teks dari gambar atau dokumen.

### 1. Instal Library Python
```bash
pip install pytesseract
```

### 2. Instal Aplikasi Tesseract-OCR

**Windows**
1. Unduh installer Tesseract dari GitHub: https://github.com/UB-Mannheim/tesseract/wiki  
2. Jalankan installer dan ikuti instruksi.  
3. Tambahkan folder instalasi ke **Environment Variables → Path**, misal:  
   ```
   C:\Program Files\Tesseract-OCR\
   ```  
4. Tes instalasi:  
   ```bash
   tesseract --version
   ```

**Linux (Debian/Ubuntu)**
```bash
sudo apt update
sudo apt install tesseract-ocr
sudo apt install libtesseract-dev
```

**macOS**
```bash
brew install tesseract
```

### 3. Konfigurasi Path di Python
Jika Tesseract belum ada di PATH, atur path di kode Python:

```python
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

### 4. Contoh Penggunaan
```python
import pytesseract
from PIL import Image

img = Image.open("contoh_gambar.png")
text = pytesseract.image_to_string(img, lang="eng")
print(text)
```

## Penggunaan

Menjalankan aplikasi (untuk Django):

```bash
python manage.py runserver
```

Lalu buka browser dan akses:

```
http://127.0.0.1:8000/
```
atau  
```
http://localhost:8000/
```

## Teknologi / Stack

- **Backend**: Python (Django)  
- **Frontend**: HTML, CSS, JavaScript  
- **Template Engine**: Django Templates  
- **Database**: SQLite (default) atau PostgreSQL  

## Kontribusi

1. Fork repository ini  
2. Buat branch baru:  
   ```bash
   git checkout -b fitur-baru
   ```  
3. Commit perubahan:  
   ```bash
   git commit -m "Menambahkan fitur baru"
   ```  
4. Push ke branch:  
   ```bash
   git push origin fitur-baru
   ```  
5. Buat Pull Request di GitHub

## Lisensi

Lisensi proyek ini belum ditentukan.  
Jika diperlukan, tambahkan file `LICENSE` dan sertakan di README.
