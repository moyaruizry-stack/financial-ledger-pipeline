import os
import sqlite3
import pandas as pd

def display_menu():
    print("\n" + "="*50)
    print(" FINANCIAL LEDGER AUTOMATION SYSTEM ")
    print("="*50)
    print("1. Generate Fresh Mock Bank Extracts")
    print("2. Run ETL Processig Pipeline (CSV -> SQL)")
    print("3. View Executive Financial Summary")
    print("4. Exit")
    print("="*50)

def fetch_summary():
    if not os.path.exists("database/ledger.db"):
        print("[Error] Database does not exist yet. Please run the ETL Pipeline first.")
        return
    
    conn = sqlite3.connect("database/ledger.db")

    print("\n--- EXECUTIVE LEDGER BREAKDOWN ---")
    query = """
    SELECT Account_Type, Flow_Type, PRINTF("$%.2f%, SUM(Amount)) as Volume
    FROM transactions
    GROUP BY Account_Type, Flow_Type;
    """
    summary_df = pd.read_sql_query(query, conn)
    print(summary_df.to_string(index=False))
    conn.close()

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    os.makedirs("database", exist_ok=True)

    while True:
        display_menu()
        choice = input("Select an option (1-4): ")

        if choice == "1":
            os.system("python generate_data.py")
        elif choice == "2":
            os.system("python etl_pipeline.py")
        elif choice == "3":
            fetch_summary()
        elif choice == "4":
            print("System shutting down. Goodbye.")
            break
        else:
            print("Invalid selection. Try again.")

