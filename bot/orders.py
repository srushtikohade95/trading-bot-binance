from typing import Dict, Any


def build_order_payload(validated: Dict[str, Any]) -> Dict[str, Any]:
    payload = {
        "symbol": validated["symbol"],
        "side": validated["side"],
        "type": validated["order_type"],
        "quantity": format(validated["quantity"], "g"),
    }

    if validated["order_type"] in {"LIMIT", "STOP"}:
        payload["price"] = format(validated["price"], "g")
        payload["timeInForce"] = validated["time_in_force"]

    if validated["order_type"] == "STOP":
        payload["stopPrice"] = format(validated["stop_price"], "g")

    return payload


def place_order_and_format_response(client, validated: Dict[str, Any]) -> Dict[str, Any]:
    payload = build_order_payload(validated)
    response = client.place_order(payload)

    return {
        "symbol": response.get("symbol"),
        "orderId": response.get("orderId"),
        "clientOrderId": response.get("clientOrderId"),
        "status": response.get("status"),
        "side": response.get("side"),
        "type": response.get("type"),
        "origQty": response.get("origQty"),
        "executedQty": response.get("executedQty"),
        "price": response.get("price"),
        "avgPrice": response.get("avgPrice"),
        "updateTime": response.get("updateTime"),
        "raw": response,
    }
