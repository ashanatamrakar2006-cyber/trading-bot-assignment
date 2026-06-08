import argparse
from bot.client import get_client
from bot.orders import place_order

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", default="BTCUSDT")
    parser.add_argument("--side", choices=['BUY', 'SELL'], required=True)
    parser.add_argument("--type", choices=['MARKET', 'LIMIT'], required=True)
    parser.add_argument("--qty", type=float, required=True)
    parser.add_argument("--price", type=float)
    args = parser.parse_args()

    client = get_client()
    try:
        res = place_order(client, args.symbol, args.side, args.type, args.qty, args.price)
        print("Success:", res)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    # --- Agent Decision Engine (Integration Point) ---
    # Currently, the agent executes orders based on CLI inputs.
    # The architecture is prepared to inject an 'AI-Decision-Module' 
    # that can replace user inputs with real-time analysis (e.g., Sentiment/ML).
    # --------------------------------------------------
    main()