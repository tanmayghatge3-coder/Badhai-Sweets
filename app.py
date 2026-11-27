from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/order", methods=["POST"])
def order():
    data = request.get_json(silent=True) or {}
    if not data.get("items") or not data.get("customerName") or not data.get("phone") or not data.get("address"):
        return jsonify({"ok": False, "error": "Please fill in your name, mobile number, address and cart."}), 400
    if not str(data.get("phone", "")).isdigit() or len(str(data.get("phone", ""))) != 10:
        return jsonify({"ok": False, "error": "Please enter a valid 10-digit mobile number."}), 400
    return jsonify({"ok": True, "message": "Order details checked. Continue to WhatsApp to send your order."})

if __name__ == "__main__":
    app.run(debug=True)
