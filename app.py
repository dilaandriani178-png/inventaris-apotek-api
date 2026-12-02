from flask import Flask, jsonify, request
from models import Obat, ObatResep

app = Flask(__name__)
data_obat = {}

@app.route("/obat", methods=["GET"])
def daftar_obat():
    return jsonify([o.info() for o in data_obat.values()]), 200

@app.route("/obat/<int:id>", methods=["GET"])
def detail_obat(id):
    obat = data_obat.get(id)
    if obat is None:
        return jsonify({"error": "Obat tidak ditemukan"}), 404
    return jsonify(obat.info()), 200

@app.route("/obat", methods=["POST"])
def tambah_obat():
    body = request.get_json()
    if body.get("dosis"):
        obat = ObatResep(body["id"], body["nama"], body["harga"],
                         body["stok"], body["kedaluwarsa"], body["dosis"])
    else:
        obat = Obat(body["id"], body["nama"], body["harga"],
                    body["stok"], body["kedaluwarsa"])
    data_obat[obat.id] = obat
    return jsonify(obat.info()), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)