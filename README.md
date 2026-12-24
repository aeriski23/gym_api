# tugas_gym_api

REST API sederhana untuk data gym (member dan langganan), dibuat untuk Tugas 3 mata kuliah **Sistem Informasi Enterprise (SIE)**, kelas IF-11, UNIKOM.

**Anggota kelompok:** Ersyad, Hadid, Ahmad Riski, Arrodhy

## Teknologi

- Python 3.11 + Flask
- PostgreSQL (localhost)
- Konfigurasi database dan token disimpan di file `.env`

## Endpoint

Semua request wajib memakai header `Authorization: Bearer <API_TOKEN>`. Tanpa token, API menjawab **401**.

| Soal | Method | Endpoint | Keterangan |
|---|---|---|---|
| 1 | POST | `/api/member` | Tambah member |
| 1 | GET | `/api/member` | Lihat semua member |
| 1 | PUT | `/api/member/<member_id>` | Ubah member |
| 1 | DELETE | `/api/member/<member_id>` | Hapus member |
| 2a | GET | `/api/subscription` | Semua data subscription |
| 2b | GET | `/api/subscription?key=2` | Subscription berdasarkan `key` (subscription_id) |
| 3a | GET | `/api/member-subscription` | Semua member beserta subscription-nya |
| 3b | GET | `/api/member-subscription?member_id=2` | Satu member beserta subscription-nya |

Parameter `key` dan `member_id` harus angka. Jika bukan angka, API menjawab **400**, sehingga aman dari SQL injection.

## Cara menjalankan

1. **Siapkan database.** Buat database `db_gym` di PostgreSQL, lalu jalankan `database/db_gym.sql` (misalnya lewat DBeaver) untuk membuat 5 tabel beserta data contohnya.
2. **Pasang library.**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Buat file `.env`.** Salin `.env.example` menjadi `.env`, lalu sesuaikan `DB_USER` dan `DB_PASSWORD` dengan PostgreSQL di komputermu.
4. **Jalankan server.**
   ```bash
   python app.py
   ```
   Server berjalan di `http://127.0.0.1:5001`.
5. **Uji di Postman.** Import `postman/API-Gym-SIE.postman_collection.json`. Token sudah diatur di level collection.

## Struktur folder

```
tugas_gym_api/
├── app.py                 # kode API
├── requirements.txt       # daftar library
├── .env.example           # contoh isi .env
├── database/db_gym.sql    # pembuatan tabel + data contoh
└── postman/               # koleksi request Postman
```
