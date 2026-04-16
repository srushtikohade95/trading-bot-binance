# Binance Futures Testnet Trading Bot

A small Python CLI application to place **MARKET**, **LIMIT**, and bonus **STOP** orders on Binance USDⓈ-M Futures Testnet.

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI input validation
- Structured code with separate API/client and CLI layers
- Logging of requests, responses, and errors to `logs/trading_bot.log`
- Exception handling for validation, API, and network errors
- Bonus: STOP order support

## Project Structure
```text
trading_bot_submission/
  bot/
    __init__.py
    client.py
    exceptions.py
    logging_config.py
    orders.py
    validators.py
  cli.py
  README.md
  requirements.txt
  .env.example
```

## Setup
1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the project root:
   ```env
   BINANCE_API_KEY=your_api_key_here
   BINANCE_API_SECRET=your_secret_key_here
   BINANCE_BASE_URL=https://demo-fapi.binance.com
   ```

## How to Run
### MARKET order
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

### LIMIT order
```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 120000
```

### STOP order (bonus)
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type STOP --quantity 0.001 --price 95000 --stop-price 96000
```

## Expected Output
- Order request summary
- Order response details (`orderId`, `status`, `executedQty`, `avgPrice` if available)
- Success or failure message

## Logs
All API requests, responses, and errors are logged to:
```text
logs/trading_bot.log
```

## Assumptions
- The user has a valid Binance Futures Testnet API key and secret.
- The symbol exists on Binance USDⓈ-M Futures Testnet.
- Quantity and price precision are accepted by the exchange for the chosen symbol.

## Notes
- If Binance rejects quantity/price precision, use a quantity or price allowed for that symbol.
- The base URL is configurable through `.env`.
