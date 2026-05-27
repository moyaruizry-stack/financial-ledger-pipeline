import pandas as pd
import random
from datetime import datetime, timedelta

# debit and Credit transactions
descriptions_debit = {
    "Payroll": (2500.00, 5000.00,"Income" ),
    "E-Transfer Received": (50.00, 200.00, "Income"),
    "ATM Cash Withdrawl": (-50.00, -150.00, "Cash"),
    "Rent Payment": (-1200.00, -1200.00, "Rent"),
}

descriptions_credit = {
    "Walmart Supercenter": (-150.00, -30.00, "Groceries"),
    "Uber Eats": (-45.00, -15.00, "Dining"),
    "Amazon Purchase": (-200.00, -20.00, "Shopping"),
    "Netflix Subscription": (-18.99, -19.99, "Subscriptions"),
    "Canadian Tire Fuel": (-70.00, -50.00, "Transportation"),
}

# random record generator
data = []
start_date = datetime(2026, 1, 1)

for i in range (100):
    current_date = start_date + timedelta(days=random.randint(0,90))

    if random.choice(["Debit", "Credit"]) == "Debit":
        desc, (low, high, _) = random.choice(list(descriptions_debit.items()))
        account = "Checking_Debit"
    else:
        desc, (low, high, _) = random.choice(list(descriptions_credit.items()))
        account = "Visa_Credit"

    amount = round(random.uniform(low, high), 2)

    data.append({
        "Transaction_Date": current_date.strftime("%Y-%m-%d"),
        "Description": desc,
        "Amount": amount,
        "Account_Type": account
    })


# Csv file time
df = pd.DataFrame(data)
df.to_csv("data/raw_transactions.csv", index=False)
print("Successfully generated 100 mock transactions in 'data/raw_transactions.csv'!")
