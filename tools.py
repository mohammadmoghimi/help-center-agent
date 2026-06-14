def recover_pin(phone):
    return f"PIN recovery started for {phone}"


def check_balance(phone):
    return f"Balance for {phone}: $42"


def activate_roaming(phone):
    return f"Roaming activated for {phone}"


def block_sim(phone):
    return f"SIM blocked for {phone}"


def change_plan(phone):
    return f"Plan changed for {phone}"


TOOL_MAP = {
    "recover_pin": recover_pin,
    "check_balance": check_balance,
    "activate_roaming": activate_roaming,
    "block_sim": block_sim,
    "change_plan": change_plan
}