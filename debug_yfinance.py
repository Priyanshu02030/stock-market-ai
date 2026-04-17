import yfinance as yf
import pandas as pd

def debug_gainers_losers():
    tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'NVDA', 'META', 'NFLX', 'AMD', 'INTC']
    
    print("Downloading data...")
    # Mimic the call in ml/utils.py
    data = yf.download(tickers, period="5d", group_by='ticker', threads=True)
    
    print("\nData Type:", type(data))
    print("\nColumns:", data.columns)
    print("\nFirst few rows:\n", data.head())
    
    print("\n--- Iterating Tickers ---")
    for ticker in tickers:
        print(f"\nProcessing {ticker}...")
        try:
            if len(tickers) > 1:
                # Try accessing as in the original code
                try:
                    hist = data[ticker]
                    print(f"  Accessed data[{ticker}] successfully.")
                    print(f"  Shape: {hist.shape}")
                    print(f"  Columns: {hist.columns}")
                    print(f"  Tail:\n{hist.tail()}")
                except KeyError:
                     print(f"  FAILED to access data[{ticker}]")
                     continue

            # Check for NaNs
            hist_dropped = hist.dropna()
            print(f"  Rows after dropna: {len(hist_dropped)}")
            
            if len(hist_dropped) >= 2:
                close = hist_dropped['Close'].iloc[-1]
                print(f"  Close: {close} (Type: {type(close)})")
            else:
                print("  Not enough data after dropna.")

        except Exception as e:
            print(f"  Error: {e}")

if __name__ == "__main__":
    debug_gainers_losers()
