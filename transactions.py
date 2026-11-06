from datetime import datetime
from storage import load_transactions, save_transactions


def add_transaction():

    transaction_type = input("type transaction:").lower().strip()

    if transaction_type == "":
        print("transaction type can't be empty")
        return

    if transaction_type not in ("expense", "income"):
        print("Invalid transaction type")
        return

    try:
        amount = int(input("amount transaction:"))
    except ValueError:
        print("amount must be a valid number!")
        return

    if amount <= 0:
        print("amount must be positive")
        return

    category = (input("category transaction:")).strip()
    if category.isdigit():
        print("category must contain text, not numbers!")
        return

    if category == "":
        print("category can't be empty")
        return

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


def view_transactions():
    transactions = load_transactions()
    if len(transactions) == 0:
        print("No transaction found!")
        return

    for transaction in transactions:
        print(f"""
        ==========================================
        ID: {transaction["id"]}
        Type: {transaction["type"]}
        Amount: {transaction["amount"]:,}
        Category: {transaction["category"]}
        Description: {transaction["description"]}
        Date: {transaction["date"]}
        ==========================================

        """)
        
