import pandas as pd
import sqlite3
import os

# 1️⃣ File paths
DATA_PATH = "../data/global_superstore.csv"
DB_PATH = "../database/global_sales.db"

# 2️⃣ Create database folder if it doesn't exist
os.makedirs("../database", exist_ok=True)

# 3️⃣ Load data
df = pd.read_csv(DATA_PATH, encoding='latin1')  # sometimes UTF-8 causes errors

print("✅ Data loaded successfully!")
print("Shape:", df.shape)
print(df.head())

# 4️⃣ Clean data
df.columns = [c.strip().replace(" ", "_") for c in df.columns]  # rename columns cleanly
df.dropna(how='all', inplace=True)  # remove empty rows

# 5️⃣ Handle duplicates
df.drop_duplicates(inplace=True)

# 6️⃣ Convert dates properly
if 'Order_Date' in df.columns:
    df['Order_Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')
if 'Ship_Date' in df.columns:
    df['Ship_Date'] = pd.to_datetime(df['Ship_Date'], errors='coerce')

#Remove unwanted symbols
df.replace(r'[\$,%,]', '', regex=True, inplace=True)

#Replace zeros with NaN (since 0 price or volume is invalid)
df.replace(0, pd.NA, inplace=True)

# 5. Handle missing values
df.dropna(inplace=True)  # remove rows with any missing data

 # 7. Reset index after cleaning
df.reset_index(drop=True, inplace=True)

# 7️⃣ Connect to SQLite and load data
conn = sqlite3.connect(DB_PATH)
table_name = "GlobalSales"
df.to_sql(table_name, conn, if_exists="replace", index=False)

print(f"✅ Data successfully loaded into '{DB_PATH}' as table '{table_name}'.")

# 8️⃣ Check a few rows from the database
query = f"SELECT * FROM {table_name} LIMIT 5;"
print(pd.read_sql_query(query, conn))

conn.close()
