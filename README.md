# Binance Futures Trading Bot

A Python-based trading bot built for Binance Futures Testnet that supports MARKET and LIMIT orders through a command-line interface.

## Features

* Binance Futures Testnet integration
* MARKET BUY / SELL orders
* LIMIT BUY / SELL orders
* Input validation using Pydantic
* Business rule validation
* Exchange rule validation
* Structured logging
* Custom exception handling
* Order status tracking
* Command Line Interface (CLI) using Typer

---

## Project Architecture

```text
CLI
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

### Why this architecture?

The application separates responsibilities into dedicated layers:

#### Models Layer

Defines the structure of incoming order requests.

Responsibilities:

* Type validation
* Data validation
* Input schema definition

#### Validation Layer

Applies business rules such as:

* LIMIT orders require a price
* MARKET orders must not include a price

#### Service Layer

Coordinates the order workflow.

Responsibilities:

* Validation
* Exchange rule checks
* Logging
* Order placement
* Order status tracking

#### Client Layer

Handles communication with Binance Futures Testnet.

Responsibilities:

* API requests
* API responses
* Exchange metadata retrieval
* Order execution

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── exceptions.py
│   ├── logging_config.py
│   ├── models.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd trading_bot
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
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

Order placed successfully
```

---

### Place a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.001 --price 50000
```

Example Output:

```text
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

## Logging

All requests, responses, and order status updates are logged to:

```text
logs/trading.log
```

Example:

```text
INFO | Order Request: {'symbol': 'BTCUSDT', ...}

INFO | Order Response: {'orderId': 14494602055, ...}

INFO | Final Order Status: {'status': 'FILLED', ...}
```

---

## Error Handling

Custom exception hierarchy:

* TradingBotError
* ValidationError
* BinanceClientError

This enables clear separation between:

* User input issues
* Business rule violations
* Exchange/API failures

---

## Design Decisions

### Why Pydantic?

Provides strong type validation and schema enforcement for order requests.

### Why a Service Layer?

Separates business logic from exchange communication.

### Why Track Final Order Status?

The initial Binance response may show an order as `NEW`. Fetching the final status provides accurate execution information such as:

* FILLED
* PARTIALLY_FILLED
* NEW

### Why Exchange Rule Validation?

Instead of validating only `quantity > 0`, the bot validates against live Binance exchange constraints such as:

* Minimum quantity
* Symbol availability

This reduces invalid order submissions.

---

## Future Improvements

* Stop Loss Orders
* Take Profit Orders
* Order Cancellation
* Position Monitoring
* WebSocket Market Data
* Unit Tests
* Docker Support

---

## Author

Yeadhu Krishna P

Built as part of the Primetrade.ai Internship Assignment.
