import os
from datetime import date, datetime
from decimal import Decimal

import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, jsonify, request
from dotenv import load_dotenv

load_dotenv()                       # baca isi file .env

app = Flask(__name__)
app.json.sort_keys = False          # urutan kolom di JSON sama seperti di tabel

TOKEN = os.getenv("API_TOKEN")      # token diambil dari .env


def rapikan(o):
    """Tanggal jadi '2026-01-10', harga jadi angka biasa."""
    if isinstance(o, (date, datetime)):
        return str(o)
    if isinstance(o, Decimal):
        return float(o)
    raise TypeError


app.json.default = rapikan


def jalankan(sql, params=None, ambil="semua"):
    """Kirim satu query ke PostgreSQL lalu kembalikan hasilnya."""
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(sql, params)          # %s diisi oleh params, aman dari SQL injection
    if ambil == "semua":
        hasil = cur.fetchall()
    elif ambil == "satu":
        hasil = cur.fetchone()
    else:
        hasil = None
    conn.commit()
    cur.close()
    conn.close()
    return hasil


@app.before_request
def cek_token():
    """Semua request wajib bawa header Authorization: Bearer <TOKEN>."""
    if request.headers.get("Authorization") != f"Bearer {TOKEN}":
        return jsonify({"status": "error", "message": "Token tidak valid"}), 401



@app.post("/api/member")
def tambah_member():
    data = request.get_json()
    hasil = jalankan(
        "INSERT INTO members (full_name, email, phone, trainer_id) "
        "VALUES (%s, %s, %s, %s) RETURNING *",
        (data["full_name"], data["email"], data.get("phone"), data.get("trainer_id")),
        ambil="satu",
    )
    return jsonify({"status": "success", "message": "Member berhasil ditambah", "data": hasil}), 201


@app.get("/api/member")
def semua_member():
    hasil = jalankan("SELECT * FROM members ORDER BY member_id")
    return jsonify({"status": "success", "data": hasil})


@app.put("/api/member/<int:member_id>")
def ubah_member(member_id):
    data = request.get_json()
    hasil = jalankan(
        "UPDATE members SET full_name = %s, email = %s, phone = %s "
        "WHERE member_id = %s RETURNING *",
        (data["full_name"], data["email"], data["phone"], member_id),
        ambil="satu",
    )
    if hasil is None:
        return jsonify({"status": "error", "message": "Member tidak ditemukan"}), 404
    return jsonify({"status": "success", "message": "Member berhasil diubah", "data": hasil})


@app.delete("/api/member/<int:member_id>")
def hapus_member(member_id):
    hasil = jalankan("DELETE FROM members WHERE member_id = %s RETURNING *", (member_id,), ambil="satu")
    if hasil is None:
        return jsonify({"status": "error", "message": "Member tidak ditemukan"}), 404
    return jsonify({"status": "success", "message": "Member berhasil dihapus", "data": hasil})


@app.get("/api/subscription")
def data_subscription():
    key = request.args.get("key")
    if key is None:
        hasil = jalankan("SELECT * FROM subscriptions ORDER BY subscription_id")
        return jsonify({"status": "success", "data": hasil})

    if not key.isdigit():
        return jsonify({"status": "error", "message": "Parameter key harus angka"}), 400
    hasil = jalankan("SELECT * FROM subscriptions WHERE subscription_id = %s", (key,), ambil="satu")
    if hasil is None:
        return jsonify({"status": "error", "message": "Data tidak ditemukan"}), 404
    return jsonify({"status": "success", "data": hasil})


SQL_LANGGANAN = """
    SELECT s.subscription_id, p.plan_name, p.price,
           s.start_date, s.end_date, s.status
    FROM subscriptions s
    JOIN membership_plans p ON p.plan_id = s.plan_id
    WHERE s.member_id = %s
    ORDER BY s.subscription_id
"""


@app.get("/api/member-subscription")
def member_subscription():
    member_id = request.args.get("member_id")
    if member_id is None:
        members = jalankan("SELECT member_id, full_name, email, phone FROM members ORDER BY member_id")
    else:
        if not member_id.isdigit():
            return jsonify({"status": "error", "message": "Parameter member_id harus angka"}), 400
        members = jalankan(
            "SELECT member_id, full_name, email, phone FROM members WHERE member_id = %s", (member_id,)
        )
        if not members:
            return jsonify({"status": "error", "message": "Member tidak ditemukan"}), 404

    for m in members:
        m["subscriptions"] = jalankan(SQL_LANGGANAN, (m["member_id"],))
    return jsonify({"status": "success", "data": members})


if __name__ == "__main__":
    app.run(debug=True, port=5001)
