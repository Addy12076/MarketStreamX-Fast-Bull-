import requests
import json

url = 'http://127.0.0.1:8000/api/trade/'
payload = {
    "symbol": "BTCUSDT",
    "side": "BUY",
    "quantity": 0.5,    # Buying 0.5 Bitcoin
    "price": 5000.00    # At price $5,000
}
try:
    print("📱 Sending Trade Request...")
    response = requests.post(url, json=payload)
    
    # 4. Print the Result
    print(f"Status Code: {response.status_code}")
    print("Response from Server:")
    print(json.dumps(response.json(), indent=4))

except Exception as e:
    print(f"❌ Error: {e}")