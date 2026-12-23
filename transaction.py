transactions = [
    {
        "id": 1,
        "type": "deposit",
        "amount": 50000,
        "category": "salary",
        "currency": "NGN"
    },
    {
        "id": 2,
        "type": "withdrawal",
        "amount": 12000,
        "category": "food",
        "currency": "NGN"
    },
    {
        "id": 3,
        "type": "deposit",
        "amount": 25000,
        "category": "freelance",
        "currency": "NGN"
    },
    {
        "id": 4,
        "type": "withdrawal",
        "amount": 8000,
        "category": "transport",
        "currency": "NGN"
    },
    {
        "id": 5,
        "type": "withdrawal",
        "amount": 15000,
        "category": "shopping",
        "currency": "NGN"
    }
]

# FILTER
def filter_deposits(transactions):
    deposits = filter(
        lambda transaction: transaction["type"] == "deposit",
        transactions
    )
    return list(deposits)

def filter_withdrawals(transactions):
    withdrawals = filter(
        lambda transaction: transaction["type"] == "withdrawal",
        transactions
    )
    return list(withdrawals)

def transac_above_tenk(transactions):
    above_10k= filter(
        lambda transaction: transaction["amount"] > 10000,
        transactions
    )
    return above_10k
def food_category(transactions):
    food = filter(
        lambda transaction: transaction["category"] == "food",
        transactions
    )
    return list(food)

# SORT
def sortAmount(transactions):
    amountSort = sorted(transactions,
    key= lambda transaction:transaction["amount"])
    return list(amountSort)

def SortbyType(transactions):
    transactionSort = sorted(transactions,
    key= lambda transaction:transaction["type"])
    return list(transactionSort)

def sortbyId(transactions):
    idSort = sorted(transactions,
    key= lambda transaction:transaction["id"])
    return list(idSort)


def calculate_total_deposit(transactions):
    deposits = filter(
        lambda transaction: transaction["type"] == "deposit",
        transactions
    )

    return sum(transaction["amount"] for transaction in deposits)

def calculate_total_withdrawals(transactions):
    deposits = filter(
        lambda transaction: transaction["type"] == "withdrawal",
        transactions
    )

    return sum(transaction["amount"] for transaction in deposits)
balance = calculate_total_deposit(transactions) - calculate_total_withdrawals(transactions)
print(balance)

# extract amount
def extract_amounts(transactions):
   return [transaction["amount"] for transaction in transactions]

# print(extract_amounts(transactions))

# Add transaction labels
def add_transaction_labels(transactions):
    labelled_transactions = []

    for transaction in transactions:
        label = (
            "Money In"
            if transaction["type"] == "deposit"
            else "Money Out"
        )

        new_transaction = {
            **transaction,
            "label": label
        }

        labelled_transactions.append(new_transaction)

    return labelled_transactions