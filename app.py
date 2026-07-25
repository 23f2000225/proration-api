from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "Proration API is running."


@app.route("/charge", methods=["POST"])
def charge():

    data = request.get_json()

    old_price = float(data["old_price"])
    new_price = float(data["new_price"])
    days_remaining = float(data["days_remaining"])
    actual_days = float(data["days_in_actual_month"])
    spec = data["spec"]

    difference = new_price - old_price

    if spec == "v1":
        charge = difference * (days_remaining / 30)

    elif spec == "v2":
        charge = difference * (days_remaining / actual_days)

    else:
        return jsonify({"error": "Invalid spec"}), 400

    return jsonify({
        "charge": charge
    })


if __name__ == "__main__":
    app.run(debug=True)