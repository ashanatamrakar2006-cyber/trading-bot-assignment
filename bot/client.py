from binance.client import Client

API_KEY = 'YOUR_API_KEY_HERE'
API_SECRET = 'YOUR_SECRET_KEY_HERE'
def get_client():
    # 'testnet=True' yahan dalna zaroori hai
    client = Client(API_KEY, API_SECRET, testnet=True)
    return client