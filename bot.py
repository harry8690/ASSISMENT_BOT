from binance.client import Client

API_KEY = "your_api_key"
API_SECRET = "your_api_secret"

client = Client(API_KEY, API_SECRET)
client.FUTURES_URL = "https://testnet.binancefuture.com"

symbol = input("Symbol (e.g. BTCUSDT): ")
side = input("BUY or SELL: ")
order_type = input("MARKET or LIMIT: ")
quantity = float(input("Quantity: "))

price = None
if order_type == "LIMIT":
    price = float(input("Price: "))

params = {
    "symbol": symbol,
    "side": side,
    "type": order_type,
    "quantity": quantity
}

if order_type == "LIMIT":
    params["price"] = price
    params["timeInForce"] = "GTC"

try:
    print("\nPlacing order...")
    order = client.futures_create_order(**params)

    print("\nORDER SUCCESS")
    print(order)

except Exception as e:
    print("ERROR:", str(e))
