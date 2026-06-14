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

@app.route("/recharge_balance", methods=["POST"])
def recharge_balance():
    data = request.get_json(force=True)
    return jsonify({
        "status": "success",
        "message": "Balance recharged successfully"
    })


@app.route("/get_usage_report", methods=["POST"])
def get_usage_report():
    return jsonify({
        "status": "success",
        "data": {
            "data_used": "2.5GB",
            "calls": "120 min",
            "sms": 45
        }
    })


@app.route("/activate_international_calls", methods=["POST"])
def activate_international_calls():
    return jsonify({
        "status": "success",
        "message": "International calls activated"
    })


@app.route("/deactivate_roaming", methods=["POST"])
def deactivate_roaming():
    return jsonify({
        "status": "success",
        "message": "Roaming deactivated"
    })


@app.route("/replace_sim", methods=["POST"])
def replace_sim():
    return jsonify({
        "status": "success",
        "message": "SIM replacement request submitted"
    })


@app.route("/get_sim_info", methods=["POST"])
def get_sim_info():
    return jsonify({
        "status": "success",
        "sim_status": "active",
        "sim_type": "4G LTE"
    })


@app.route("/enable_call_forwarding", methods=["POST"])
def enable_call_forwarding():
    return jsonify({
        "status": "success",
        "message": "Call forwarding enabled"
    })


@app.route("/disable_call_forwarding", methods=["POST"])
def disable_call_forwarding():
    return jsonify({
        "status": "success",
        "message": "Call forwarding disabled"
    })


@app.route("/get_offers", methods=["POST"])
def get_offers():
    return jsonify({
        "status": "success",
        "offers": [
            "50% off data packs",
            "Free night calls",
            "Unlimited WhatsApp pack"
        ]
    })


@app.route("/report_network_issue", methods=["POST"])
def report_network_issue():
    return jsonify({
        "status": "success",
        "message": "Network issue reported. Ticket created."
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0" ,port=5000, debug=True)