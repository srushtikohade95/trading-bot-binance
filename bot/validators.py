from bot.exceptions import ValidationError

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP"}
VALID_TIF = {"GTC", "IOC", "FOK"}


def validate_inputs(symbol, side, order_type, quantity, price=None, stop_price=None, time_in_force="GTC"):
    symbol = str(symbol).strip().upper()
    side = str(side).strip().upper()
    order_type = str(order_type).strip().upper()
    time_in_force = str(time_in_force).strip().upper()

    if not symbol or not symbol.endswith("USDT"):
        raise ValidationError("symbol must be a non-empty USDT futures symbol like BTCUSDT")

    if side not in VALID_SIDES:
        raise ValidationError("side must be BUY or SELL")

    if order_type not in VALID_ORDER_TYPES:
        raise ValidationError("order type must be MARKET, LIMIT, or STOP")

    if quantity is None or float(quantity) <= 0:
        raise ValidationError("quantity must be greater than 0")

    if order_type in {"LIMIT", "STOP"}:
        if price is None or float(price) <= 0:
            raise ValidationError("price is required and must be greater than 0 for LIMIT/STOP orders")
        if time_in_force not in VALID_TIF:
            raise ValidationError("time-in-force must be GTC, IOC, or FOK")

    if order_type == "STOP":
        if stop_price is None or float(stop_price) <= 0:
            raise ValidationError("stop-price is required and must be greater than 0 for STOP orders")

    validated = {
        "symbol": symbol,
        "side": side,
        "order_type": order_type,
        "quantity": float(quantity),
    }

    if price is not None:
        validated["price"] = float(price)
    if stop_price is not None:
        validated["stop_price"] = float(stop_price)
    if order_type in {"LIMIT", "STOP"}:
        validated["time_in_force"] = time_in_force

    return validated
