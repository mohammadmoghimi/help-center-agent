from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/recover_pin", methods=["POST"])
def recover_pin():

    data = request.get_json(force=True)
    phone = data.get("phone", "unknown")

    return jsonify({
        "status": "success",
        "message": f"PIN recovery started for {phone}"
    })


@app.route("/check_balance", methods=["POST"])
def check_balance():

    data = request.get_json(force=True)

    return jsonify({
        "status": "success",
        "balance": 42
    })


@app.route("/activate_roaming", methods=["POST"])
def activate_roaming():

    return jsonify({
        "status": "success",
        "message": "Roaming activated"
    })


@app.route("/block_sim", methods=["POST"])
def block_sim():

    return jsonify({
        "status": "success",
        "message": "SIM blocked successfully"
    })


@app.route("/change_plan", methods=["POST"])
def change_plan():

    return jsonify({
        "status": "success",
        "message": "Plan updated successfully"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0" ,port=5000, debug=True)