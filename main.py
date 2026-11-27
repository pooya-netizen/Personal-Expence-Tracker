from transactions import add_transaction, view_transactions, delete_transaction, edit_transaction
from storage import load_transactions

while True:
    print("""
    ========== Personal Expense Tracker ==========

    1. Add Transaction
    2. View Transactions
    3. Financial Summary
    4. Search Transactions
    5. Delete Transaction
    6. Edit Transaction
    7. Exit
    """)
    try:
        user_message = int(input("Choose an option:"))
        # print("Your input is:", user_message)
    except ValueError:
        print("input must be number(ex: 1 - 2 - 3 - 4 - 5)")
        continue

    if user_message not in (1, 2, 3, 4, 5, 6):
        print("number must be (1 or 2 or 3 or 4 or 5 or 6)")
        continue

    if user_message == 1:
        add_transaction()

    if user_message == 2:
        view_transactions()

    if user_message == 3:
        income = 0
        expense = 0
        Transactions = load_transactions()
        for Transaction in Transactions:
            if Transaction["type"] == "income":
                income += Transaction["amount"]
            elif Transaction["type"] == "expense":
                expense += Transaction["amount"]

        print(f"""
        ========== Financial Summary ==========

        Total Income: {income:,}
        Total Expense: {expense:,}
        Balance: {(income - expense):,}
        """)

    if user_message == 4:
        category = input("Enter Category:").strip().lower()
        transactions = load_transactions()
        for transaction in transactions:
            if transaction["category"].strip().lower() == category:
                print(transaction)

    if user_message == 5:
        delete_transaction()

    if user_message == 6:
        edit_transaction()

    if user_message == 7:
        break
