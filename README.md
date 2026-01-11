# TopUp Django Portfolio (Demo)

Project portfolio website top up sederhana (Django + SQLite + Bootstrap CDN).

## Fitur
- Homepage
- Produk (list & detail) + nominal/item
- Akun: register, login, logout, reset password (email via console backend)
- Checkout: buat order
- Pesanan saya (list & detail)
- Cek pesanan tanpa login (kode order + email)
- Pembayaran (Mock Gateway) + webhook signature (HMAC)
- TopUp API (Mock Provider): PROCESSING -> SUCCESS/FAILED
- Notifikasi:
  - Email (console)
  - WhatsApp (console)

## Tech Stack
- Python 3.10+
- Django 5.x
- SQLite
- Bootstrap 5 (CDN)

## Cara Menjalankan (Windows)
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# buat file .env (contoh lihat .env.example jika ada)
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py runserver