
from fastapi import FastAPI

app = FastAPI()

countries = [
    ("Germany", "EUR"),
    ("France", "EUR"),
    ("Italy", "EUR"),
    ("Spain", "EUR"),
    ("Netherlands", "EUR"),
    ("United Kingdom", "GBP"),
    ("Switzerland", "CHF"),
    ("Sweden", "SEK"),
    ("Denmark", "DKK")
]

names = [
    "Alex", "John", "Sara", "Mike", "David",
    "Emma", "Oliver", "Sophia", "Daniel", "Laura",
    "James", "Maria", "Robert", "Anna", "Chris"
]

payment_methods = [
    "Visa", "Mastercard", "PayPal",
    "SEPA", "Apple Pay", "Google Pay"
]

plans = [
    "DAZN Super Sports",
    "DAZN Unlimited",
    "DAZN Unlimited Plus",
    "DAZN Total",
    "DAZN Full",
    "DAZN Sports"
]

tiers = ["Mobile", "Standard", "Premium", "Ultimate"]

billing_options = [
    "Monthly Flex",
    "Annual Pay Monthly",
    "Annual Pay Upfront"
]

statuses = ["success", "success", "success", "failed", "pending"]

devices = ["Smart TV", "Mobile", "Laptop", "Tablet", "Gaming Console"]

signup_channels = [
    "Website", "Mobile App", "Smart TV App", "Partner"
]

# Generate 45 customer payment records

payments = []

for i in range(45):

    country, currency = countries[i % len(countries)]

    record = {
        "payment_id": 1001 + i,
        "customer_id": 5001 + i,
        "name": names[i % len(names)],
        "country": country,
        "platform": "DAZN",
        "amount": [9.99, 14.99, 19.99, 29.99, 39.99][i % 5],
        "payment_method": payment_methods[i % len(payment_methods)],
        "currency": currency,
        "status": statuses[i % len(statuses)],
        "tier_type": tiers[i % len(tiers)],
        "plan_name": plans[i % len(plans)],
        "subscription_type": billing_options[i % len(billing_options)],
        "age": 20 + (i % 40),
        "device_type": devices[i % len(devices)],
        "signup_channel": signup_channels[i % len(signup_channels)]
    }

    payments.append(record)


# Introduce NULL values for data cleaning practice

payments[5]["name"] = None
payments[10]["age"] = None
payments[15]["payment_method"] = None
payments[20]["amount"] = None
payments[25]["country"] = None
payments[30]["tier_type"] = None
payments[35]["status"] = None
payments[40]["device_type"] = None


# Introduce 5 duplicate records

payments.append(payments[2].copy())
payments.append(payments[8].copy())
payments.append(payments[12].copy())
payments.append(payments[20].copy())
payments.append(payments[30].copy())


# API endpoints

@app.get("/")
def home():
    return {"message": "DAZN Payments API is running"}

@app.get("/payments")
def get_payments():
    return payments
