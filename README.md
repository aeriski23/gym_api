# API Gym

Tugas 3 mata kuliah Sistem Informasi Enterprise (SIE), kelas IF-11, Universitas Komputer Indonesia. API ini ditulis dengan Python Flask dan mengambil data dari database PostgreSQL `db_gym` di localhost.

Kelompok: Ahmad Riski, Mochamad Ersyad Ali Ramadhan, Hadid Firdaus, dan Muhammad Abdurrahman Arrody.

## Yang dipakai

- Python 3.11, Flask, psycopg2-binary, python-dotenv
- PostgreSQL 16 di port 5432
- Postman untuk pengujian

## Endpoint

Setiap request harus membawa header `Authorization: Bearer <API_TOKEN>`. Kalau token kosong atau salah, API membalas 401.

| Soal | Method | Endpoint | Keterangan |
|---|---|---|---|
| 1 | POST | `/api/member` | Tambah member |
| 1 | GET | `/api/member` | Lihat semua member |
| 1 | PUT | `/api/member/<member_id>` | Ubah member |
| 1 | DELETE | `/api/member/<member_id>` | Hapus member |
| 2a | GET | `/api/subscription` | Semua data subscription |
| 2b | GET | `/api/subscription?key=2` | Subscription dengan `subscription_id` = key |
| 3a | GET | `/api/member-subscription` | Semua member beserta subscription-nya |
| 3b | GET | `/api/member-subscription?member_id=2` | Satu member beserta subscription-nya |

`key` dan `member_id` harus angka. Nilai seperti `abc` dibalas 400, dan data yang tidak ada dibalas 404. Semua nilai dari pengguna masuk ke query lewat placeholder `%s` milik psycopg2, jadi nilai itu tidak bisa mengubah perintah SQL.

## Cara menjalankan

1. Buat database `db_gym` di PostgreSQL, lalu jalankan `database/db_gym.sql` (misalnya lewat DBeaver). Script ini membuat 5 tabel dan mengisi data contoh: 4 member dan 5 subscription.
2. Pasang library:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Salin `.env.example` menjadi `.env`, lalu isi `DB_USER` dan `DB_PASSWORD` sesuai PostgreSQL di komputer kamu.
4. Jalankan `python app.py`. Server jalan di `http://127.0.0.1:5001`. Port 5000 tidak dipakai karena di macOS port itu sudah dipakai AirPlay Receiver.
5. Di Postman, import `postman/API-Gym-SIE.postman_collection.json`. Token contoh `sie-gym-token-123` sudah dipasang di level collection, jadi request bisa langsung dikirim.

Hasil pengujian Postman ada di folder `screenshot/`, urut dari `01-create.png` sampai `10-3b-member-subscription-member_id.png`.

## Isi folder

```
gym_api/
├── app.py                 # kode API
├── requirements.txt       # daftar library
├── .env.example           # contoh isi .env
├── .gitignore             # .env dan .venv tidak ikut diunggah
├── database/db_gym.sql    # pembuatan tabel dan data contoh
├── postman/               # koleksi request Postman
└── screenshot/            # hasil pengujian dan diagram alur
```
