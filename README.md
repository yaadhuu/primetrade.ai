# Binance Futures Trading Bot

A Python CLI application for placing and tracking orders on Binance Futures Testnet using a clean layered architecture, Pydantic validation, exchange rule enforcement, and structured logging.

Built as part of the Primetrade.ai Python Developer Internship Shortlisting Assignment.

---

## What This Does

This bot allows users to place **MARKET**, **LIMIT**, and **STOP-LIMIT** orders on Binance Futures Testnet (USDT-M) directly from the command line.

Before submitting any order to the exchange, the application validates both business rules and live exchange constraints. Every request, response, and final order status is logged for traceability.

The application was tested against live Binance Futures Testnet endpoints rather than mocked responses.

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API wrapper
│   ├── exceptions.py      # Custom exception hierarchy
│   ├── logging_config.py  # Structured logging setup
│   ├── models.py          # Pydantic order models
│   ├── orders.py          # Order service layer
│   └── validators.py      # Business and exchange validation
│
├── tests/
│   ├── conftest.py
│   └── test_validators.py
│
├── logs/
│   └── trading.log
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Setup

### 1. Create Binance Futures Testnet Account

Register at:

https://testnet.binancefuture.com

Generate API credentials from the Futures Testnet dashboard.

> Important: Futures Testnet uses different API credentials from the regular Binance exchange. Production Binance API keys will not work.

---

### 2. Clone Repository

```bash
git clone https://github.com/yaadhuu/primetrade.ai.git
cd primetrade.ai
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

Or copy the template:

```bash
cp .env.example .env
```

---

## Usage

### Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

Example Output:

```text
Order Request
----------------------------------------
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

Order Response
----------------------------------------
order_id: 14494602055
status: FILLED
symbol: BTCUSDT
side: BUY
type: MARKET
executed_qty: 0.0010
avg_price: 63423.200000

✓ Order placed successfully
```

---

### Place a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.001 --price 50000
```

Example Output:

```text
Order Request
----------------------------------------
Symbol: BTCUSDT
Side: BUY
Type: LIMIT
Quantity: 0.001
Price: 50000.0

Order Response
----------------------------------------
order_id: 14494958921
status: NEW
symbol: BTCUSDT
side: BUY
type: LIMIT
executed_qty: 0.0000
avg_price: 0.00
```

---

### Place a STOP-LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --order-type STOP_LIMIT --quantity 0.001 --price 59000 --stop-price 59500
```

---

## Architecture

```text
CLI (Typer)
    │
    ▼
OrderRequest (Pydantic Model)
    │
    ▼
Validation Layer
    │
    ▼
Order Service
    │
    ▼
Binance Client
    │
    ▼
Binance Futures Testnet
```

Each layer has a single responsibility:

* CLI handles user interaction
* Models define request schemas
* Validators enforce business rules
* Order Service orchestrates workflows
* Binance Client communicates with the exchange

This separation keeps the code maintainable and easy to extend.

---

## Validation

Two levels of validation are performed before an order reaches the exchange.

### Business Rule Validation

* MARKET orders must not include a price
* LIMIT orders must include a price
* STOP_LIMIT orders must include a price
* STOP_LIMIT orders must include a stop price
* Quantity must be greater than zero

### Exchange Validation

The application retrieves exchange metadata from Binance and validates:

* Symbol availability
* Minimum order quantity

Using exchange metadata reduces invalid order submissions before they reach the API.

---

## Logging

All requests, responses, and final order status updates are written to:

```text
logs/trading.log
```

Example:

```text
INFO | Order Request: {'symbol': 'BTCUSDT', 'side': 'BUY', 'order_type': 'MARKET', 'quantity': 0.001}

INFO | Order Response: {'orderId': 14494602055, 'status': 'NEW', ...}

INFO | Final Order Status: {'status': 'FILLED', 'avgPrice': '63423.2', ...}
```

The application records both the initial exchange response and the final order status because Binance often returns `NEW` immediately after order creation.

---

## Error Handling

Custom exception hierarchy:

```text
TradingBotError
├── ValidationError
└── BinanceClientError
```

This separates:

* Invalid user input
* Business rule violations
* Exchange/API failures

and provides more meaningful error messages.

---

## Testing

Run tests using:

```bash
pytest
```

Example:

```text
=========================
3 passed
=========================
```

The tests focus on validation logic and run without requiring Binance credentials.

---

## Bonus Feature Implemented

### STOP-LIMIT Orders

In addition to MARKET and LIMIT orders, the application supports STOP-LIMIT orders.

This feature required:

* Extending the order model
* Additional validation rules
* New Binance API integration logic
* CLI support for stop prices

---

## Challenges Worth Mentioning

### Binance Futures Testnet Authentication

Public endpoints such as `ping()` and `get_server_time()` worked correctly, but authenticated Futures requests failed with:

```text
APIError(code=-2015): Invalid API-key, IP, or permissions for action
```

After debugging the issue, I discovered that Binance Futures Testnet requires separate API credentials from the main Binance exchange.

---

### Market Orders Returning NEW Instead of FILLED

Initially, market orders returned:

```text
status = NEW
executedQty = 0
```

which appeared incorrect.

Further investigation revealed that the initial response only confirms order acceptance. To provide accurate execution details, I added a second API call to retrieve the final order status.

---

### Exchange Rule Validation

The first implementation only checked whether quantity was greater than zero.

During testing, Binance rejected some orders because they violated symbol-specific trading constraints such as minimum lot size requirements.

This led to validating orders against live exchange metadata rather than relying on hardcoded assumptions.

---

### Growing Complexity in the Order Workflow

The initial prototype called Binance methods directly from a script.

As validation, logging, and status tracking were added, responsibilities became mixed together. Introducing an `OrderService` layer made the workflow easier to understand, test, and extend.

---

## Author

**Yeadhu Krishna P**

GitHub: https://github.com/yaadhuu

Email: [yeadhukrishna.p@gmail.com](mailto:yeadhukrishna.p@gmail.com)
