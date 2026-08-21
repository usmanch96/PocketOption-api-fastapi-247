# ⚡ PocketOption OTC 24/7 REST API System

> **Enterprise-grade, 24/7 self-healing REST API & WebSocket data engine for PocketOption (Real & OTC asset pairs).**  
> Designed to stream real-time tick price feeds, record customizable M1 candle histories, and power automated binary options trading bots, algorithmic strategies, and signal generators.

![Contact Developer](https://img.shields.io/badge/Contact_Developer-Telegram-blue?style=for-the-badge&logo=telegram)  
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)  
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)  
![License](https://img.shields.io/badge/License-Commercial_Source_Code-emerald?style=for-the-badge)

---

## 🛒 Commercial License & Purchase Source Code

Looking for the complete, production-ready source code with full rights and 1-on-1 developer support?

### What’s Included in the Full Package:

- 📦 **100% Full Unlocked Source Code** (`app.py`, `worker.py`, `database.py`, `delete_asset.py`, and `pypocketoption/` engine).
- 🚀 **1-Click Automated Windows Launcher** (`start_api.bat`).
- ⚡ **Unlimited Personal & Commercial License** (Deploy on unlimited VPS / dedicated servers).
- 🛠️ **24/7 Developer Support & Setup Assistance**.
- 🔄 **Lifetime Code Updates & Protocol Improvements**.

📩 **Contact on Telegram to Buy**: [@usmanch069](https://t.me/usmanch069)  
💳 **Accepted Payment Methods**: USDT (TRC20), Binance Pay, Crypto.

---

## 🚀 Key System Features

- 📈 **Configurable Historical M1 Candle Storage**: Easily configure historical data retention directly via `.env` (e.g. `RETENTION_DAYS=8` or any custom duration). The SQLite engine automatically maintains a clean rolling window.
- 🚫 **100% Anti-Repaint Guarantee**: Live ticks stream into an in-memory aggregator (`RUNNING_CANDLES`). ONLY finalized, closed M1 candles are written to SQLite to completely eliminate indicator/signal repainting.
- 💰 **Historical Payout Rate Tracking**: Every M1 candle record stores the exact real-time payout percentage recorded at that specific minute.
- 🕒 **Dynamic Multi-Timezone Engine**: Query timestamps in any global timezone format (e.g. `UTC`, `UTC+6`, `EST`, `IST`, `PST`, `+5.5`, `-5`). Defaults seamlessly to your `.env` setting.
- 🔄 **Dynamic 24/7 Asset Discovery**: Automatically scans and streams all active PocketOption markets (forex, commodities, crypto, and stock OTC pairs including `#` prefixed symbols like `#AAPL_otc`, `#AXP_otc`).
- 🛡️ **Bulletproof Self-Healing Architecture**:
  - Automatically detects network drops and WebSocket disconnects.
  - Automatically purges expired sessions and re-authenticates fresh.
  - Automatically identifies downtime gaps and backfills missed candles sequentially without rate-limit collisions.
- 📊 **Real-Time ASCII Terminal UI**: Live terminal dashboard featuring colored status indicators, demo balance, active streams counter, and visual progress bars.
- 🌐 **Interactive Glassmorphic Web Portal**: Built-in dark-mode dashboard at `http://127.0.0.1:8000/` for interactive API sandbox testing and market monitoring.

---

## 🏗️ Architecture & Project Structure

```
PocketOption Fastapi/
├── pypocketoption/        # High-performance PocketOption Socket.IO / EIO=4 Engine
│   ├── stable_api.py      # High-level API client wrapper
│   ├── api.py             # Event router & WebSocket lifecycle manager
│   ├── auth.py            # Headless / GUI persistent session manager
│   └── types.py           # Typed models & data structures
├── app.py                 # FastAPI REST Server, Timezone Engine & Web Portal
├── worker.py              # 24/7 Background Daemon, Streamer & Gap-Filler
├── database.py            # SQLite Persistence Layer & Rolling Retention Daemon
├── delete_asset.py        # Interactive CLI Data Maintenance & Purge Tool
├── start_api.bat          # 1-Click Windows Production Launcher
├── requirements.txt       # System Dependencies
├── .env                   # Environment Credentials & Retention Settings
└── .env.example           # Example Template for Environment Variables
```

---

## ⚙️ Configuration (`.env`)

Configure your PocketOption credentials and parameters in `.env`:

```ini
# PocketOption Account Credentials
PocketOption_EMAIL=your_email@example.com
PocketOption_PASSWORD=your_password

# Default API Output Timezone (e.g. UTC, UTC+6, EST, IST, +5.5)
timezone=UTC

# Number of days of historical M1 candle data to bootstrap and retain (e.g. 1, 3, 7, 8, 14, 30)
RETENTION_DAYS=8
```

---

## 🚀 Quick Start Guide

### 1. Install Dependencies

```bash
pip install -r requirements.txt
playwright install
```

### 2. Launch the System

```bash
python -m uvicorn app:app --host 127.0.0.1 --port 8000 --log-level warning
```

*Or double-click `start_api.bat` on Windows.*

---

## 📡 REST API Documentation

### 1. Web Portal & Sandbox

- **Endpoint**: `GET /`
- **Description**: Glassmorphic dark-mode web portal for exploring API stats and querying pairs in real-time.

---

### 2. Markets & Live Payouts

- **Endpoint**: `GET /api/v1/markets`
- **Description**: Returns all open and active OTC/regular pairs, clean display names, and real-time payout percentages.

**Sample Response**:

```json
{
  "timezone": "UTC",
  "total_assets": 124,
  "data": [
    {
      "symbol": "EURUSD_otc",
      "display_name": "EURUSD",
      "payout_percent": 92,
      "is_active": true
    },
    {
      "symbol": "#AAPL_otc",
      "display_name": "AAPL",
      "payout_percent": 90,
      "is_active": true
    }
  ]
}
```

---

### 3. Historical M1 Candles

- **Endpoint**: `GET /api/v1/candles`
- **Description**: Retrieves historical M1 candles in chronological order with custom timezone formatting.

**Query Parameters**:

| Parameter  | Type      | Required | Default | Description                                                      |
| ---------- | --------- | -------- | ------- | ---------------------------------------------------------------- |
| `symbol`   | `string`  | **Yes**  | —       | Asset symbol (e.g. `EURUSD_otc`, `AAPL_otc`, or `%23AAPL_otc`)   |
| `limit`    | `integer` | No       | `1000`  | Number of M1 candles to retrieve (1 to 50,000)                   |
| `timezone` | `string`  | No       | `.env`  | Timezone name/offset (e.g. `UTC`, `UTC+6`, `EST`, `IST`, `+5.5`) |

**Sample Request**:

```http
GET /api/v1/candles?symbol=EURUSD_otc&limit=2&timezone=UTC
```

**Sample Response**:

```json
{
  "symbol": "EURUSD_otc",
  "timeframe": "1m",
  "timezone": "UTC",
  "candle_count": 2,
  "candles": [
    {
      "time": "2026-08-21 12:00:00",
      "open": 1.08500,
      "high": 1.08520,
      "low": 1.08490,
      "close": 1.08515,
      "volume": 42,
      "payout": 92
    },
    {
      "time": "2026-08-21 12:01:00",
      "open": 1.08515,
      "high": 1.08540,
      "low": 1.08510,
      "close": 1.08535,
      "volume": 38,
      "payout": 92
    }
  ]
}
```

---

## 🗑️ Database Maintenance Tool

Easily inspect stored candles and purge individual pairs or perform a total database reset using the built-in maintenance utility:

```bash
python delete_asset.py
```

---

## 💬 Get In Touch / Inquiries

For custom integrations, white-label solutions, or private commercial purchases:

- **Telegram**: [@usmanch069](https://t.me/usmanch069)
