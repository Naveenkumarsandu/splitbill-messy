import re


def to_float(value):
    if not isinstance(value, str) or re.fullmatch(r"\d+\.\d{2}", value) is None:
        raise ValueError("amount must be a rupee string with two decimal places")
    return float(value)


def round_rupees(value):
    return round(to_float(value), 2)


def as_money(value):
    if isinstance(value, str):
        return f"{round_rupees(value):.2f}"
    return f"{value:.2f}"
