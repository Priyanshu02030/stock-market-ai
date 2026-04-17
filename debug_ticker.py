import yfinance as yf
print("Testing yf.Ticker...")
try:
    apple = yf.Ticker("AAPL")
    hist = apple.history(period="5d")
    print("History fetched:")
    print(hist.head())
    if hist.empty:
        print("History is empty.")
except Exception as e:
    print(f"Error: {e}")
