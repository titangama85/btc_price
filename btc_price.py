import requests

def get_btc_price():
    url = "https://api.coindesk.com/v1/bpi/currentprice/BTC.json"
    response = requests.get(url)
    data = response.json()
    price = data["bpi"]["USD"]["rate"]
    print(f"💰 Current Bitcoin Price: ${price}")

if __name__ == "__main__":
    get_btc_price()
