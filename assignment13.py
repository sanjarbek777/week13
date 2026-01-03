import requests

def get_crypto_data(limit):
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {"vs_currency": "usd","order": "market_cap_desc","per_page": limit,"page": 1}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  
        return response.json()

    except requests.exceptions.ConnectionError:
        print("No internet connection")
    except requests.exceptions.HTTPError:
        print("API error occurred")
    except requests.exceptions.Timeout:
        print("Request timed out")

    return None

def main():
    print("Cryptocurrency Price Analyzer")

    try:
        limit = int(input("how many cryptocurrencies you want to see"))
        if limit <= 0:
            raise ValueError

    except ValueError:
        print("Please enter a valid positive number")
        return
    data = get_crypto_data(limit)

    if not data:
        return

    print(" Cryptocurrencies by Market Cap:\n")
    print(f"{'Name':15} {'Price (USD)':>15} {'Market Cap':>20}")
    print("-" * 55)

    for coin in data:
        name = coin["name"]
        price = coin["current_price"]
        market_cap = coin["market_cap"]

        print(f"{name:15} {price:15,.2f} {market_cap:20,}")

if __name__ == "__main__":
    main()
