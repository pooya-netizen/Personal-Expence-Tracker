# Personal Expense Tracker

A simple command-line application built with Python for managing personal income and expenses.

The application allows users to record, view, search, edit, and delete financial transactions. It also provides a financial summary to help users keep track of their income, expenses, and overall balance.

## Features

- **Add Transactions:** Record new income or expense transactions with an amount, category, and description.
- **View Transactions:** Display all recorded transactions.
- **Pagination:** Navigate through transactions in smaller pages instead of displaying everything at once.
- **Financial Summary:** View total income, total expenses, and the current balance.
- **Search Transactions:** Find specific transactions using search criteria.
- **Edit Transactions:** Update the information of an existing transaction.
- **Delete Transactions:** Remove a transaction using its ID.
- **Data Persistence:** Save transaction data in a JSON file and load it when the application starts.
- **Automatic File Creation:** Automatically create the data file if it does not exist.

## Technologies

- Python
- JSON
- Git
- GitHub

The application uses Python's standard library and does not require any external packages.

## Project Structure

```text
Personal-Expense-Tracker/
│
├── main.py
├── transactions.py
├── storage.py
│
├── data/
│   └── transactions.json
│
├── README.md
└── .gitignore
```

### File Description

| File | Description |
|---|---|
| `main.py` | Handles the main menu and application flow. |
| `transactions.py` | Contains the functions for managing transactions. |
| `storage.py` | Handles loading and saving transaction data. |
| `data/transactions.json` | Stores the transaction records. |
| `README.md` | Provides information about the project. |
| `.gitignore` | Specifies files and directories that Git should ignore. |

## Transaction Data Structure

Each transaction contains the following fields:

| Field | Description |
|---|---|
| `id` | A unique identifier for the transaction. |
| `type` | The transaction type: `income` or `expense`. |
| `amount` | The transaction amount. |
| `category` | The transaction category. |
| `description` | Additional information about the transaction. |
| `date` | The date when the transaction was created. |

All transaction records are stored in JSON format.

## Requirements

- Python 3.12 or later

No additional packages are required.

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/pooya-netizen/Personal-Expense-Tracker.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Personal-Expense-Tracker
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## Data Storage

Transaction data is stored in:

```text
data/transactions.json
```

The application loads existing transactions when it starts and saves changes whenever transaction data is modified.

The transaction data file is excluded from Git tracking through `.gitignore` to prevent personal financial information from being accidentally uploaded to GitHub.