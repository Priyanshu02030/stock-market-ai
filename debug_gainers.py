from ml.utils import get_gainers_losers
try:
    g, l = get_gainers_losers()
    print("Gainers:", g)
    print("Losers:", l)
    if not g and not l:
        print("Both lists are empty.")
except Exception as e:
    print(f"An error occurred: {e}")
