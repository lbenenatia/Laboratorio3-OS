from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "mensaje": "Hola desde Docker + Flask",
        "version": "1.0",
        "entorno": os.getenv("FLASK_ENV", "development")
    })

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/items")
def items():
    return jsonify({"items": ["manzana", "banana", "naranja"]})

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)