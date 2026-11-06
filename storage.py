import json


def load_transactions():
    with open("data/transactions.json", "r") as file:
        transactions = json.load(file)
        return transactions


def save_transactions(transactions):
    with open("data/transactions.json", "w") as file:
        json.dump(transactions, file)
