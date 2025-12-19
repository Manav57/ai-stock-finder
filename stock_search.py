import yfinance as yf

def is_valid_symbol(symbol):
    try:
        data = yf.download(symbol, period="5d", progress=False)
        return not data.empty
    except:
        return False


def resolve_stock(stock_name):
    name = stock_name.lower().strip().replace(" ", "")

    # Known mappings
    mapping = {
        "tatasteel": "TATASTEEL",
        "reliance": "RELIANCE",
        "relianceindustries": "RELIANCE",
        "tcs": "TCS",
        "infosys": "INFY",
        "hdfcbank": "HDFCBANK",
        "icicibank": "ICICIBANK",
        "apple": "AAPL",
        "tesla": "TSLA"
    }

    base = mapping.get(name, stock_name.upper())

    # Try NSE
    if is_valid_symbol(base + ".NS"):
        return base + ".NS"

    # Try BSE
    if is_valid_symbol(base + ".BO"):
        return base + ".BO"

    # Try US
    if is_valid_symbol(base):
        return base

    return None
