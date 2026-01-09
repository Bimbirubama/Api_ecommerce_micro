from flask import Flask, jsonify, request

app = Flask(__name__)

# Dummy data diperbarui agar sesuai dengan kebutuhan UI
reviews = [
    {"id": 1, "product_id": 101, "user_name": "Budi", "comment": "Barangnya bagus banget!", "rating": 5},
    {"id": 2, "product_id": 102, "user_name": "Siti", "comment": "Lumayan, tapi pengiriman lama", "rating": 3},
    {"id": 3, "product_id": 101, "user_name": "Agus", "comment": "Kurang suka sama bahannya", "rating": 2},
]

@app.route('/reviews', methods=['GET'])
def get_all_reviews():
    return jsonify(reviews)

# Mendapatkan ulasan berdasarkan ID Produk (Ini yang paling sering dipakai Flutter)
@app.route('/reviews/product/<int:product_id>', methods=['GET'])
def get_reviews_by_product(product_id):
    filtered_reviews = [r for r in reviews if r["product_id"] == product_id]
    return jsonify(filtered_reviews)

# Tambah review baru
@app.route('/reviews', methods=['POST'])
def create_review():
    data = request.get_json() or {}

    # Sesuaikan field dengan yang dikirim dari Flutter
    required_fields = ["product_id", "user_name", "comment", "rating"]
    missing = [field for field in required_fields if field not in data]
    
    if missing:
        return jsonify({"message": f"Missing fields: {', '.join(missing)}"}), 400

    # Logika ID yang lebih aman
    new_id = reviews[-1]["id"] + 1 if reviews else 1
    
    new_review = {
        "id": new_id,
        "product_id": int(data["product_id"]),
        "user_name": data["user_name"],
        "comment": data["comment"],
        "rating": int(data["rating"])
    }
    
    reviews.append(new_review)
    return jsonify(new_review), 201

if __name__ == '__main__':
    # Pastikan port sesuai dan bisa diakses dari emulator/HP
    app.run(debug=True, host='0.0.0.0', port=5002)