# Binance Futures Trading Bot

A Python CLI application for placing and tracking orders on Binance Futures Testnet — built with clean layered architecture, Pydantic validation, exchange rule enforcement, and structured logging.

Built as part of the Primetrade.ai Python Developer Internship Assignment.

---

## What This Does

This bot lets you place **MARKET**, **LIMIT**, and **STOP-LIMIT** orders on Binance Futures Testnet (USDT-M) directly from your terminal. It validates your input before it ever touches the exchange, logs everything to a file, and gives you clear feedback on whether your order was accepted, filled, or pending.

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API wrapper
│   ├── exceptions.py      # Custom exception hierarchy
│   ├── logging_config.py  # Structured logging setup
│   ├── models.py          # Pydantic order models
│   ├── orders.py          # Order service layer
│   └── validators.py      # Business + exchange rule validation
│
├── tests/
│   ├── conftest.py
│   └── test_validators.py
│
├── logs/
│   └── trading.log        # Sample log from live testnet runs
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Setup

### 1. Get Testnet API Keys

Register at [Binance Futures Testnet](https://testnet.binancefuture.com) and generate API credentials.

> **Important:** These are separate from regular Binance API keys — regular keys will fail with `APIError(-2015)`.

### 2. Clone and Install

```bash
git clone https://github.com/yaadhuu/primetrade.ai.git
cd primetrade.ai
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
```

Edit `.env`:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

---

## Usage

### Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

Output:

```
Order Request
----------------------------------------
Symbol:       BTCUSDT
Side:         BUY
Type:         MARKET
Quantity:     0.001

Order Response
----------------------------------------
order_id:     14494602055
status:       FILLED
symbol:       BTCUSDT
side:         BUY
type:         MARKET
executed_qty: 0.0010
avg_price:    63423.200000

✓ Order placed successfully
```

---

### Place a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.001 --price 50000
```

Output:

```
Order Request
----------------------------------------
Symbol:       BTCUSDT
Side:         BUY
Type:         LIMIT
Quantity:     0.001
Price:        50000.0

Order Response
----------------------------------------
order_id:     14494958921
status:       NEW
symbol:       BTCUSDT
side:         BUY
type:         LIMIT
executed_qty: 0.0000
avg_price:    0.00
```

---

### Place a STOP-LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --order-type STOP --quantity 0.001 --price 59000 --stop-price 59500
```

---

## Architecture

```
CLI (Typer)
    │
    ▼
OrderRequest (Pydantic Model)      ← type + schema validation
    │
    ▼
Validation Layer                   ← business rules
    │
    ▼
Order Service                      ← orchestrates workflow, logging, status tracking
    │
    ▼
Binance Client                     ← API communication only
    │
    ▼
Binance Futures Testnet
```

Each layer has one job. The Binance client doesn't know about business rules. The validator doesn't know about the CLI. This separation made the code significantly easier to extend and debug as requirements grew.

---

## Validation

Two levels of validation run before any order reaches the exchange:

**Business rules (local):**
- LIMIT and STOP orders must include a price
- MARKET orders must not include a price
- Quantity must be a positive number

**Exchange rules (live from Binance):**
- Symbol must be actively trading on the exchange
- Quantity must meet the minimum lot size for that specific symbol

Validating against live exchange metadata — not just `quantity > 0` — eliminates a class of rejections that would otherwise only surface as cryptic API errors.

---

## Logging

All requests, responses, and final order status updates are written to `logs/trading.log`:

```
INFO | Order Request: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
INFO | Order Response: {'orderId': 14494602055, 'status': 'NEW', 'executedQty': '0', ...}
INFO | Final Order Status: {'status': 'FILLED', 'executedQty': '0.001', 'avgPrice': '63423.2'}
```

The log captures both the initial API response and a follow-up status check — because Binance often returns `NEW` on the first response even for market orders that fill immediately.

---

## Error Handling

Custom exception hierarchy:

```
TradingBotError
├── ValidationError       → bad input or business rule violation
└── BinanceClientError    → API errors, network failures
```

Each error type produces a specific, actionable message. A wrong price format, an unsupported symbol, and a network timeout all surface differently instead of collapsing into a generic crash.

---

## Testing

```bash
pytest
```

Validation logic is covered with Pytest. Tests run against the validator directly — no API calls or credentials needed.

```
======================
2 passed in 0.05s
======================
```

---

## Challenges Worth Mentioning

**Testnet authentication failures**

Public endpoints like `ping()` worked fine, but authenticated Futures requests kept returning `APIError(-2015): Invalid API-key, IP, or permissions for action`. After debugging request headers and double-checking env vars, I discovered Binance Futures Testnet requires entirely separate API credentials from the main exchange. Not obvious from the docs — generating new Futures-specific keys resolved it.

**Market orders returning `NEW` instead of `FILLED`**

After placing the first market order, the API came back with `status: NEW` and `executedQty: 0`. Initially looked like a failed order. After investigating, I learned the initial response only confirms order *acceptance*, not execution. Added a second status-fetch call to get the actual fill details — which is why the logs show both the initial response and a final status.

**Exchange rule validation**

My first pass only checked `quantity > 0`. During testing, I hit rejections from Binance for quantities below their minimum lot size for specific symbols. This led to pulling live `exchangeInfo` metadata and validating against it directly — which made the validator significantly more robust and closer to how production systems actually handle this.

**Growing complexity in the service layer**

The initial prototype called Binance methods directly from the script. As validation and logging requirements grew, the code became hard to follow and harder to test. Introducing an `OrderService` layer to coordinate the workflow was the turning point — validation, logging, and API calls each became independently testable.

---

## Author

**Yeadhu Krishna P**
[GitHub](https://github.com/yaadhuu) · yeadhukrishna.p@gmail.com
