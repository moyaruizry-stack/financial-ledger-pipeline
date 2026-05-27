import pandas as pd
import sqlite3

def load_and_clean_data(filepath):
    """Ingests the raw CSV and standardizes data formats."""
    df = pd.read_csv(filepath)
    df['Transaction_Date'] = pd.to_datetime(df['Transaction_Date'])
    return df

def categorize_transactions(row):
    """Rules engine to classify transaction type and budget category."""
    desc = row['Description']
    amount = row['Amount']

    # rule 1: segment money received (inflow) vs spent (outflow)
    flow_type = "Inflow" if amount > 0 else "Outflow"

    # rule 2: text mapping for categories
    if "Payroll" in desc or "Received" in desc:
        category = "Income"
    elif "Walmart" in desc:
        category = "Groceries"
    elif "Uber Eats" in desc:
        category = "Dining"
    elif "Amazon" in desc:
        category = "Shopping"
    elif "Netflix" in desc:
        category = "Subscriptions"
    elif "Fuel" in desc:
        category = "Transportation"
    elif "Rent" in desc:
        category = "Rent"
    elif "ATM" in desc:
        category = "Cash"
    else:
        category = "General/Other"

def run_pipeline():
    print("Starting financial pipeline processing...")

    # ingest
    df = load_and_clean_data("data/raw_transactions.csv")

    # define function (to fix error)
    def categorize_transaction(row):
        description = row['Description'].lower()

        if 'coffee' in description or 'starbucks' in description:
            return pd.Series(['Expense', 'Food & Dining'])
        elif 'payroll' in description:
            return pd.Series(['Income', 'Salary'])
        else:
            return pd.Series(['Expense', 'Transportation'])

    # transform & enrich
    df[['Flow_Type', 'Category']] = df.apply(categorize_transaction, axis=1)
   
    # absolute value amount for standardized accounting tracking
    df['Amount'] = df['Amount'].abs()
                             
    # load into databse
    conn=sqlite3.connect("data/transactions.db")

    # automatically writes the dataframe into a SQL table named 'transactions'
    df.to_sql("transactions", conn, if_exists="replace", index=False)

    conn.close()
    print("Pipeline complete. Data successfully loaded into SQLite database: 'data/transactions.db'")
          
if __name__ == "__main__":
    run_pipeline()

