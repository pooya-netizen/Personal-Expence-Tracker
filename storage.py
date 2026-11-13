import json
from pathlib import Path


def load_transactions():
    if not Path("data/transactions.json").exists():
        create_transaction_file()

    with open("data/transactions.json", "r") as file:
        transactions = json.load(file)
        return transactions


def save_transactions(transactions):
    with open("data/transactions.json", "w") as file:
        json.dump(transactions, file)


def create_transaction_file():
    with open("data/transactions.json", "w") as file:
        json.dump([], file)
