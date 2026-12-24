
import pandas as pd
import numpy as np

# Initialize random generator
rng = np.random.default_rng(42)

# Number of accounts
num_accounts = 12000

# Load existing customer dataset
customers = pd.read_csv("dataset/customers.csv")

# Account categories
account_types = [
    "Savings",
    "Current",
    "Fixed Deposit"
]

account_statuses = [
    "Active",
    "Dormant",
    "Closed"
]

# Generate accounts
accounts = pd.DataFrame({

    "account_id": range(10001, 10001 + num_accounts),

    "customer_id": rng.choice(
        customers["Customer ID"],
        num_accounts
    ),

    "branch_id": rng.integers(
        1, 21, num_accounts
    ),

    "account_type": rng.choice(
        account_types,
        num_accounts,
        p=[0.65, 0.20, 0.15]
    ),

    "account_balance": rng.integers(
        1000, 2000000, num_accounts
    ),

    "opening_date": rng.choice(
        pd.date_range("2020-01-01", "2026-01-01"),
        num_accounts
    ),

    "account_status": rng.choice(
        account_statuses,
        num_accounts,
        p=[0.75, 0.15, 0.10]
    )
})

# Display first five records
print("\nFIRST FIVE ACCOUNTS")
print(accounts.head())

# Dataset dimensions
print("\nDATASET SHAPE")
print(accounts.shape)

# Account type distribution
print("\nACCOUNT TYPE DISTRIBUTION")
print(accounts["account_type"].value_counts())

# Account status distribution
print("\nACCOUNT STATUS DISTRIBUTION")
print(accounts["account_status"].value_counts())

# Check customer relationships
unmatched_customers = (
    ~accounts["customer_id"].isin(customers["Customer ID"])
).sum()

print("\nUNMATCHED CUSTOMER IDs")
print(unmatched_customers)

# Export dataset
accounts.to_csv(
    "dataset/accounts.csv",
    index=False
)

print("\nAccounts dataset generated successfully!")
