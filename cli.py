import argparse
import sys
from bot.client import BinanceFuturesClient

def main():
    # Configure the argument parser
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    
    # Define arguments
    parser.add_argument("--symbol", required=True, type=str, help="Trading Symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, type=str, choices=["BUY", "SELL"], help="Order Side")
    parser.add_argument("--type", required=True, type=str, choices=["MARKET", "LIMIT"], help="Order Type")
    parser.add_argument("--quantity", required=True, type=float, help="Order Quantity")
    parser.add_argument("--price", type=float, help="Order Price (Required for LIMIT orders)")

    # Parse arguments
    args = parser.parse_args()

    # --- 1. VALIDATION ---
    if args.quantity <= 0:
        print("\n[!] Error: Quantity must be positive.")
        sys.exit(1)
    
    if args.type == "LIMIT" and (args.price is None or args.price <= 0):
        print("\n[!] Error: Price is required for LIMIT orders.")
        sys.exit(1)

    # --- 2. EXECUTION ---
    try:
        print(f"\n--- Connecting to Binance Testnet ---")
        print(f"Sending {args.side} {args.type} order for {args.quantity} {args.symbol}...")
        
        client = BinanceFuturesClient()
        response = client.place_order(
            symbol=args.symbol, 
            side=args.side, 
            order_type=args.type, 
            quantity=args.quantity, 
            price=args.price
        )
        
        # --- 3. OUTPUT ---
        print("\n" + "="*30)
        print("      ORDER SUCCESSFUL      ")
        print("="*30)
        print(f"Order ID:     {response.get('orderId')}")
        print(f"Symbol:       {response.get('symbol')}")
        print(f"Status:       {response.get('status')}")
        print(f"Type:         {response.get('type')}")
        print(f"Side:         {response.get('side')}")
        print(f"Avg Price:    {response.get('avgPrice', '0.00')}")
        print(f"Executed Qty: {response.get('executedQty', '0.00')}")
        print("="*30)
        print("Log saved to logs/ folder.\n")
        
    except Exception as e:
        print(f"\n[!] System Error: {e}")

if __name__ == "__main__":
    main()