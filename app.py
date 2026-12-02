from datetime import datetime
from flask import Flask, jsonify, request
from models import Obat, ObatResep

app = Flask(__name__)
data_obat = {}

def format_tanggal_valid(teks):
    try:
        datetime.strptime(teks, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False

def validasi(body, lengkap=True):
    """Mengembalikan pesan error (str) jika tidak valid, atau None jika valid."""
    if not body:
        return "Body JSON kosong atau formatnya tidak valid"
    if lengkap:
        for field in ("id", "nama", "harga", "stok", "kedaluwarsa"):
            if field not in body or body[field] in ("", None):
                return f"Field '{field}' wajib diisi"
    if "id" in body and (not isinstance(body["id"], int) or isinstance(body["id"], bool)):
        return "ID harus berupa bilangan bulat"
    if "nama" in body and not isinstance(body["nama"], str):
        return "Nama harus berupa teks"
    if "harga" in body and (not isinstance(body["harga"], (int, float))
                            or isinstance(body["harga"], bool) or body["harga"] < 0):
        return "Harga harus berupa angka >= 0"
    if "stok" in body and (not isinstance(body["stok"], int)
                           or isinstance(body["stok"], bool) or body["stok"] < 0):
        return "Stok harus berupa bilangan bulat >= 0"
    if "kedaluwarsa" in body and not format_tanggal_valid(body["kedaluwarsa"]):
        return "Kedaluwarsa harus berformat YYYY-MM-DD"
    if "dosis" in body and not isinstance(body["dosis"], str):
        return "Dosis harus berupa teks"
    return None

@app.route("/obat", methods=["GET"])
def daftar_obat():
    try:
        return jsonify([o.info() for o in data_obat.values()]), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500

@app.route("/obat/<int:id>", methods=["GET"])
def detail_obat(id):
    try:
        obat = data_obat.get(id)
        if obat is None:
            return jsonify({"error": "Obat tidak ditemukan"}), 404
        return jsonify(obat.info()), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500

@app.route("/obat", methods=["POST"])
def tambah_obat():
    try:
        body = request.get_json(silent=True)
        pesan = validasi(body)
        if pesan:
            return jsonify({"error": pesan}), 400
        if body["id"] in data_obat:
            return jsonify({"error": "ID obat sudah digunakan"}), 400

        if body.get("dosis"):
            obat = ObatResep(body["id"], body["nama"], body["harga"],
                             body["stok"], body["kedaluwarsa"], body["dosis"])
        else:
            obat = Obat(body["id"], body["nama"], body["harga"],
                        body["stok"], body["kedaluwarsa"])
        data_obat[obat.id] = obat
        return jsonify(obat.info()), 201
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500

@app.route("/obat/<int:id>", methods=["PUT"])
def ubah_obat(id):
    try:
        obat = data_obat.get(id)
        if obat is None:
            return jsonify({"error": "Obat tidak ditemukan"}), 404
        body = request.get_json(silent=True)
        pesan = validasi(body, lengkap=False)
        if pesan:
            return jsonify({"error": pesan}), 400

        obat.nama = body.get("nama", obat.nama)
        obat.harga = body.get("harga", obat.harga)
        obat.kedaluwarsa = body.get("kedaluwarsa", obat.kedaluwarsa)
        if "dosis" in body and isinstance(obat, ObatResep):
            obat.dosis = body["dosis"]
        if "stok" in body:
            obat.set_stok(body["stok"])
        return jsonify(obat.info()), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500

@app.route("/obat/<int:id>", methods=["DELETE"])
def hapus_obat(id):
    try:
        if id not in data_obat:
            return jsonify({"error": "Obat tidak ditemukan"}), 404
        del data_obat[id]
        return jsonify({"pesan": "Obat berhasil dihapus"}), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500

@app.errorhandler(404)
def tidak_ditemukan(e):
    return jsonify({"error": "Endpoint tidak ditemukan"}), 404

@app.errorhandler(405)
def metode_salah(e):
    return jsonify({"error": "Metode HTTP tidak diizinkan"}), 405

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)