from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/recover_pin", methods=["POST"])
def recover_pin():

    data = request.json
    phone = data.get("phone")

    return jsonify({
        "status": "success",
        "message": f"PIN reset link sent to {phone}"
    })


@app.route("/check_balance", methods=["POST"])
def check_balance():

    data = request.json

    return jsonify({
        "status": "success",
        "balance": 42
    })


@app.route("/activate_roaming", methods=["POST"])
def activate_roaming():

    data = request.json

    return jsonify({
        "status": "success",
        "message": "Roaming activated"
    })


@app.route("/block_sim", methods=["POST"])
def block_sim():

    data = request.json

    return jsonify({
        "status": "success",
        "message": "SIM blocked successfully"
    })


@app.route("/change_plan", methods=["POST"])
def change_plan():

    data = request.json

    return jsonify({
        "status": "success",
        "message": "Plan updated"
    })


if __name__ == "__main__":
    app.run(port=5000, debug=True)