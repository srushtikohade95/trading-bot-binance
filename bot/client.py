import hashlib
import hmac
import logging
import os
import time
from typing import Dict, Any
from urllib.parse import urlencode

import requests
from dotenv import load_dotenv

from bot.exceptions import BinanceAPIError

load_dotenv()


class BinanceFuturesClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        self.base_url = os.getenv("BINANCE_BASE_URL", "https://demo-fapi.binance.com")
        self.timeout = 15
        self.logger = logging.getLogger(self.__class__.__name__)

        if not self.api_key or not self.api_secret:
            raise BinanceAPIError("Missing BINANCE_API_KEY or BINANCE_API_SECRET in .env")

    def _sign_params(self, params: Dict[str, Any]) -> str:
        query_string = urlencode(params, doseq=True)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        return f"{query_string}&signature={signature}"

    def _headers(self) -> Dict[str, str]:
        return {"X-MBX-APIKEY": self.api_key}

    def _request(self, method: str, path: str, signed: bool = False, params: Dict[str, Any] | None = None):
        params = params or {}
        url = f"{self.base_url}{path}"

        try:
            if signed:
                params["timestamp"] = int(time.time() * 1000)
                params["recvWindow"] = 5000
                signed_query = self._sign_params(params)
                self.logger.info("API Request | method=%s | url=%s | params=%s", method, url, params)
                response = requests.request(
                    method=method,
                    url=f"{url}?{signed_query}",
                    headers=self._headers(),
                    timeout=self.timeout,
                )
            else:
                self.logger.info("API Request | method=%s | url=%s | params=%s", method, url, params)
                response = requests.request(
                    method=method,
                    url=url,
                    params=params,
                    headers=self._headers(),
                    timeout=self.timeout,
                )

            self.logger.info("API Response | status_code=%s | body=%s", response.status_code, response.text)
        except requests.RequestException as exc:
            self.logger.exception("Network error during API request")
            raise BinanceAPIError(f"Network error: {exc}") from exc

        try:
            data = response.json()
        except ValueError as exc:
            raise BinanceAPIError(f"Non-JSON response from Binance: {response.text}") from exc

        if response.status_code >= 400:
            msg = data.get("msg", response.text)
            code = data.get("code", "UNKNOWN")
            raise BinanceAPIError(f"HTTP {response.status_code} | code={code} | msg={msg}")

        return data

    def ping(self):
        return self._request("GET", "/fapi/v1/ping", signed=False)

    def place_order(self, payload: Dict[str, Any]):
        return self._request("POST", "/fapi/v1/order", signed=True, params=payload)
