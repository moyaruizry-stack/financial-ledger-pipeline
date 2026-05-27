# Corporate Transaction Ledger & Automated Classification Pipeline

## Executive Summary
This project is a production-ready financial data infrastructure pipeline designed to automate the ingestion, transformation, and storage of banking data. The system ingests raw, unstructured banking and credit card transaction statements (via CSV), standardizes the transactional data schemas, classifies cash flows into **Inflows (Money Received)** and **Outflows (Money Spent)**, and maps liabilities (**Credit**) versus liquid assets (**Debit**). 

The processed financial records are cleanly structured and loaded directly into a relational SQLite database layer for advanced analytical querying.

---

## Project Architecture & Data Flow
1. **Ingestion Layer:** Reads raw, heterogeneous transactional CSV extracts.
2. **Processing & Rules Engine:** Python script standardizes date formats, separates inflows/outflows, handles missing data values, and uses a keyword matrix to dynamically sort transactions into deterministic budget categories.
3. **Database Layer:** Normalizes data structures and writes records from the memory-optimized DataFrame layer into a structured relational SQL database (`SQLite3`).

---

## Repository Layout
```text
├── data/
│   └── raw_transactions.csv       # The generated sample mock data
├── database/
│   └── ledger.db                  # The local relational SQLite database
├── src/
│   ├── generate_data.py           # Synthetic financial data generator engine
│   ├── pipeline.py                 # Core ETL (Extract, Transform, Load) processing script
│   └── analysis_queries.sql       # Pre-compiled corporate production analytical SQL queries
├── app.py                         # Interactive command-line control console
├── requirements.txt               # System environment dependencies
└── README.md                      # Project documentation and executive overview
