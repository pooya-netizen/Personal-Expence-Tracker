from datetime import datetime
from storage import load_transactions
from storage import save_transactions


def add_transaction():
    transaction_type = input("type transaction:").lower()
    if transaction_type not in ("expense", "income"):
        print("Invalid transaction type")
        return

    try:
        amount = int(input("amount transaction:"))
    except ValueError:
        print("amount must be a number!")
        return

    if amount <= 0:
        print("amount must be positive")
        return

    category = input("category transaction:")

    description = input("description:")
    date = datetime.now().date().isoformat()

    transactions = load_transactions()

    if len(transactions) == 0:
        new_id = 1
    else:
        new_id = transactions[-1]["id"] + 1

    transaction = {
        "id": new_id,
        "type": transaction_type,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    transactions.append(transaction)
    save_transactions(transactions)

