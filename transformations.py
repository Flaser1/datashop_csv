

from decimal import Decimal, InvalidOperation

def normalize_order(raw: dict) -> dict:
    for field in ("order_id", "customer_name", "status", "amount", "country", "note"):
        if not isinstance(raw[field], str):
            raise TypeError(f"{field} must be text")

    order_id = int(raw["order_id"].strip())
    if order_id <= 0:
        raise ValueError("order_id must be positive")

    customer_name = raw["customer_name"].strip()
    if customer_name == "":
        raise ValueError("customer_name must not be empty")

    status = raw["status"].strip().lower()
    if status not in {"paid", "pending", "cancelled"}:
        raise ValueError("Unsupported status")

    try:
        amount = Decimal(raw["amount"].strip().replace(",", "."))
    except InvalidOperation as exc:
        raise ValueError("Invalid amount") from exc
    if not amount.is_finite() or amount < 0:
        raise ValueError("Amount must be finite and non-negative")

    return {
        "order_id": order_id,
        "customer_name": customer_name,
        "status": status,
        "amount": amount,
        "country": raw["country"].strip().upper() or "UNKNOWN",
        "note": raw["note"].strip(),
    }

def normalize_orders(orders: list[dict]) -> list[dict]:
    clean = []
    rejected = []
    accepted_ids = set()
    for order in orders:
        try:
            clean_order = normalize_order(order)
        except (ValueError, TypeError) as exc:
            rejected.append({
                **order,
                "reason": f"{exc}"
            })
            continue
        clean.append(clean_order)
        accepted_ids.add(clean_order["order_id"])

    return clean, rejected, accepted_ids



