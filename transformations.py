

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

def transform_orders(raw_orders: list[dict], source_file: str) -> tuple[list[dict], list[dict]]:
    clean = []
    rejected = []
    accepted_ids = set()

    for record_number, raw in enumerate(raw_orders, start=1):
        try:
            order = normalize_order(raw)
            if order["order_id"] in accepted_ids:
                raise ValueError("Duplicate order_id")
        except (KeyError, TypeError, ValueError) as exc:
            rejected.append({
                "source_file": source_file,
                "record_number": record_number,
                "raw_order_id": raw.get("order_id"),
                "error_type": type(exc).__name__,
                "reason": str(exc),
            })
        else:
            accepted_ids.add(order["order_id"])
            clean.append(order)

    return clean, rejected



