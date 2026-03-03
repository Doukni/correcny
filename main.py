import argparse
import requests
import os
from dotenv import load_dotenv

load_dotenv()

parser = argparse.ArgumentParser()

parser.add_argument("--key")
parser.add_argument("--amount", type=float, required=True)
parser.add_argument("--from_currency", required=True)
parser.add_argument("--to_currency", required=True)

args = parser.parse_args()

# Hent API key
api_key = args.key if args.key else os.getenv("API_KEY")

if not api_key:
    print("Du mangler API key")
    exit()

# API kald
url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{args.from_currency}"
response = requests.get(url)
data = response.json()

if data["result"] != "success":
    print("API fejl eller forkert nøgle")
    exit()

rate = data["conversion_rates"].get(args.to_currency.upper())

if not rate:
    print("Ugyldig valuta")
    exit()

result = args.amount * rate

print(f"{args.amount} {args.from_currency.upper()} = {round(result,2)} {args.to_currency.upper()}")