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

def recharge_balance(phone):
    return safe_post(f"{BASE_URL}/recharge_balance", {"phone": phone})


def get_usage_report(phone):
    return safe_post(f"{BASE_URL}/get_usage_report", {"phone": phone})


def activate_international_calls(phone):
    return safe_post(f"{BASE_URL}/activate_international_calls", {"phone": phone})


def deactivate_roaming(phone):
    return safe_post(f"{BASE_URL}/deactivate_roaming", {"phone": phone})


def replace_sim(phone):
    return safe_post(f"{BASE_URL}/replace_sim", {"phone": phone})


def get_sim_info(phone):
    return safe_post(f"{BASE_URL}/get_sim_info", {"phone": phone})


def enable_call_forwarding(phone):
    return safe_post(f"{BASE_URL}/enable_call_forwarding", {"phone": phone})


def disable_call_forwarding(phone):
    return safe_post(f"{BASE_URL}/disable_call_forwarding", {"phone": phone})


def get_offers(phone):
    return safe_post(f"{BASE_URL}/get_offers", {"phone": phone})


def report_network_issue(phone):
    return safe_post(f"{BASE_URL}/report_network_issue", {"phone": phone})

TOOL_MAP = {
    "recover_pin": recover_pin,
    "check_balance": check_balance,
    "activate_roaming": activate_roaming,
    "block_sim": block_sim,
    "change_plan": change_plan,
    "recharge_balance": recharge_balance,
    "get_usage_report": get_usage_report,
    "activate_international_calls": activate_international_calls,
    "deactivate_roaming": deactivate_roaming,
    "replace_sim": replace_sim,
    "get_sim_info": get_sim_info,
    "enable_call_forwarding": enable_call_forwarding,
    "disable_call_forwarding": disable_call_forwarding,
    "get_offers": get_offers,
    "report_network_issue": report_network_issue
}