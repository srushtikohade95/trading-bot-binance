class ValidationError(Exception):
    """Raised when CLI input validation fails."""


class BinanceAPIError(Exception):
    """Raised when Binance API returns an error or request fails."""
