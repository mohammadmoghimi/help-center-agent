import requests

BASE_URL = "http://127.0.0.1:5000"


def safe_post(url, payload):

    try:
        print("\n[DEBUG] REQUEST URL:", url)
        print("[DEBUG] PAYLOAD:", payload)

        res = requests.post(
            url,
            json=payload,
            timeout=10
        )

        print("[DEBUG] STATUS:", res.status_code)
        print("[DEBUG] RAW RESPONSE:", repr(res.text))

        if not res.text or res.text.strip() == "":
            return {
                "status": "error",
                "message": "EMPTY RESPONSE RECEIVED"
            }

        return res.json()

    except Exception as e:

        print("[DEBUG ERROR]", str(e))

        return {
            "status": "error",
            "message": str(e)
        }


def recover_pin(phone):

    return safe_post(
        f"{BASE_URL}/recover_pin",
        {"phone": phone}
    )


def check_balance(phone):

    return safe_post(
        f"{BASE_URL}/check_balance",
        {"phone": phone}
    )


def activate_roaming(phone):

    return safe_post(
        f"{BASE_URL}/activate_roaming",
        {"phone": phone}
    )


def block_sim(phone):

    return safe_post(
        f"{BASE_URL}/block_sim",
        {"phone": phone}
    )


def change_plan(phone):

    return safe_post(
        f"{BASE_URL}/change_plan",
        {"phone": phone}
    )


TOOL_MAP = {
    "recover_pin": recover_pin,
    "check_balance": check_balance,
    "activate_roaming": activate_roaming,
    "block_sim": block_sim,
    "change_plan": change_plan
}