import requests
import json

url = "http://127.0.0.1:8002/payments"

response = requests.get(url)

payments = response.json()

with open("payments.json", "w") as file:
    json.dump(payments, file, indent=4)

print("Payment records fetched:", len(payments))
print("Data saved successfully!")