# Trading Bot — Binance Futures Testnet CLI

A production-ready command-line application that places **Market** and **Limit** orders on the [Binance Futures Testnet](https://testnet.binancefuture.com).

---

## Prerequisites

- Python 3.9+
- A Binance Futures Testnet account with API credentials  
  (Register at <https://testnet.binancefuture.com>)

---

## Setup

### 1. Clone & install dependencies

```bash
cd trading_bot
pip install -r requirements.txt
```

### 2. Set environment variables

**Linux / macOS**

```bash
export BINANCE_TESTNET_API_KEY="your_testnet_api_key"
export BINANCE_TESTNET_API_SECRET="your_testnet_api_secret"
```

**Windows (PowerShell)**

```powershell
$env:BINANCE_TESTNET_API_KEY = "your_testnet_api_key"
$env:BINANCE_TESTNET_API_SECRET = "your_testnet_api_secret"
```

### 3. Run the CLI

The entry point is `bot/cli.py`. Run it as a module:

```bash
python -m bot.cli --help
```

Or directly:

```bash
python bot/cli.py --help
```

---

## Usage Examples

### Place a MARKET BUY order

```bash
python -m bot.cli \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --quantity 0.001
```

### Place a LIMIT SELL order

```bash
python -m bot.cli \
  --symbol ETHUSDT \
  --side SELL \
  --type LIMIT \
  --quantity 0.01 \
  --price 2500.00
```

### Enable debug mode (shows full tracebacks)

```bash
python -m bot.cli \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --quantity 0.001 \
  --debug
```

---

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py         # Package exports
│   ├── client.py           # Binance testnet client wrapper
│   ├── orders.py           # Order construction & placement logic
│   ├── validators.py       # Input validation functions
│   ├── logging_config.py   # File logger configuration
│   └── cli.py              # CLI entry point (Typer + Rich)
├── requirements.txt
└── README.md
```

---

## Logging

All API requests, responses, and errors are logged to `trading_bot.log` in the project root.  
Terminal output is clean and user-facing; technical details live in the log file.

---

## Error Handling

| Scenario | Behavior |
|---|---|
| Missing env vars | Clear error message, exit code 1 |
| Invalid input (e.g., missing price for LIMIT) | Validation error panel, exit code 1 |
| Binance API rejection | Error panel with API message, exit code 1 |
| Network failure | Generic error message; full traceback only in `--debug` mode |

---

## License

MIT
