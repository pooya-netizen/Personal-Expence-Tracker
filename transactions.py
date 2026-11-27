from datetime import datetime
from storage import load_transactions, save_transactions
import math


def add_transaction():

    transactions = load_transactions()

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
    current_page = 1
    item_per_page = 5
    total_pages = math.ceil(len(transactions) / item_per_page)
    while True:
        display_page(transactions, current_page, item_per_page)

        print(f"""page {current_page} of {total_pages}
            N. Next Page
            P. Previous Page
            E. Exit
        """)

        input_user = (input("Choose an option:").lower().strip())
        if input_user.isdigit():
            print("you can't enter number")
            continue

        if input_user not in ("n", "p", "e"):
            print("input must be N or P or E")
            continue

        if input_user == "n" and total_pages > current_page:
            current_page += 1
        elif input_user == "n" and total_pages == current_page:
            print("you already on the last page!")
        elif input_user == "p" and current_page > 1:
            current_page -= 1
        elif input_user == "p" and current_page == 1:
            print("you already on the first page!")
        elif input_user == "e":
            break


def display_page(transactions, page, item_per_page):
    start = (page - 1) * item_per_page
    end = start + item_per_page
    page_transactions = transactions[start:end]

    for tr in page_transactions:
        print(f"""
        ==========================================
        ID: {tr["id"]}
        Type: {tr["type"]}
        Amount: {tr["amount"]:,}
        Category: {tr["category"]}
        Description: {tr["description"]}
        Date: {tr["date"]}
        ==========================================
        """)


def delete_transaction():
    transactions = load_transactions()
    try:
        transaction_id = int(input("Enter id transaction:"))
    except ValueError:
        print("id can't be char")
        return

    for tr in transactions:
        if tr["id"] == transaction_id:
            answer = input(
                f"Are you Sure delete transaction with ID {tr['id']} (Y/N)").lower().strip()
            if answer == "y":
                transactions.remove(tr)
                save_transactions(transactions)
                return
            elif answer == "n":
                return
            else:
                print("Invalid input")
                return

    print("not found")


def edit_transaction():
    transactions = load_transactions()
    if len(transactions) == 0:
        print("There are no transactions")
        return
    list_id = []

    for tr in transactions:
        list_id.append(tr["id"])

    try:
        transaction_id = int(input("enter transaction id: ").strip())
        if transaction_id not in list_id:
            print("theres no transaction with this id")
            return
    except ValueError:
        print("id can't be char")
        return
    for transaction in transactions:
        if transaction["id"] == transaction_id:
            print(transaction)
            print("-" * 10)
            type_info = input(
                "what kind of information you want to change?").strip().lower()
            if type_info == "amount":
                try:
                    new_value = int(input("enter new value:").strip())
                    if new_value <= 0:
                        print("amount must be positive")
                        return
                    transaction[type_info] = new_value
                    save_transactions(transactions)
                    return
                except ValueError:
                    print("value is not valid")
                    return

            elif type_info in ("type", "category", "description"):
                new_value = input("enter new value:").strip()

                if type_info == "type":
                    if new_value.lower() not in ("income", "expense"):
                        print("type must be «income» or «expense»")
                        return
                    else:
                        new_value = new_value.lower()

                if type_info in ("category", "description") and len(new_value) == 0:
                    print("can't be empty")
                    return

                transaction[type_info] = new_value
                save_transactions(transactions)
                return

            elif type_info not in ("type", "category", "description", "amount", "id", "date"):
                print("the type is not valid")
                return
            elif type_info in ("id", "date"):
                print("you can't change it")
                return
