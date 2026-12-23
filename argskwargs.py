# def summarize_transactions(*args, **kwargs):
#     total_sum = sum(args)

#     print( {
#         "total": total_sum,
#         "currency": kwargs.get("currency", "NGN")
#     })

# summarize_transactions(100, 300, 400, currency="NGN")

# transaction_count = 0;

# def record_transaction():
#     transaction_count += 1

# record_transaction()
# print(transaction_count)

def create_bank_account(initial_balance):
    balance = initial_balance
    def deposit(amount):
        nonlocal balance
        balance  += amount
        return balance
    
deposit = create_bank_account(5000)
print(deposit(1000))