# ==============================
# SUPPLY CHAIN DATA ANALYTICS
# FINAL VERSION (TAB FIXED)
# ==============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------
# STEP 1: LOAD DATASET (IMPORTANT FIX)
# ------------------------------
try:
    df = pd.read_csv("supply_chain_data.csv", sep='\t')
    print("Dataset Loaded Successfully!\n")
except:
    print("Error: File not found.")
    exit()

# ------------------------------
# STEP 2: CLEAN COLUMN NAMES
# ------------------------------
df.columns = df.columns.str.strip().str.replace(" ", "_").str.lower()

print("Columns in dataset:\n", df.columns)
print("\nFirst 5 rows:\n", df.head())

# ------------------------------
# STEP 3: DESCRIPTIVE ANALYSIS
# ------------------------------

print("\nStatistical Summary:\n")
print(df.describe())

# ------------------------------
# STEP 4: KEY ANALYSIS
# ------------------------------

# Average Shipping Time
if 'shipping_times' in df.columns:
    avg_ship = df['shipping_times'].mean()
    print("\nAverage Shipping Time:", avg_ship)

# Average Cost
if 'costs' in df.columns:
    avg_cost = df['costs'].mean()
    print("Average Cost:", avg_cost)

    high_cost = df[df['costs'] > avg_cost]
    print("High Cost Shipments:", len(high_cost))

# Supplier Performance
if 'supplier_name' in df.columns and 'shipping_times' in df.columns:
    supplier_perf = df.groupby('supplier_name')['shipping_times'].mean()
    print("\nSupplier Performance:\n", supplier_perf)

    slow_suppliers = supplier_perf[supplier_perf > supplier_perf.mean()]
    print("\nSlow Suppliers:\n", slow_suppliers)

# ------------------------------
# STEP 5: VISUALIZATION
# ------------------------------

# 1. Shipping Time Distribution
if 'shipping_times' in df.columns:
    plt.figure()
    sns.histplot(df['shipping_times'], kde=True)
    plt.title("Shipping Time Distribution")
    plt.xlabel("Days")
    plt.ylabel("Frequency")
    plt.show()

# 2. Cost vs Transport Mode
if 'transportation_modes' in df.columns and 'costs' in df.columns:
    plt.figure()
    sns.boxplot(x='transportation_modes', y='costs', data=df)
    plt.title("Cost by Transport Mode")
    plt.xlabel("Transport Mode")
    plt.ylabel("Cost")
    plt.show()

# 3. Supplier Performance
if 'supplier_name' in df.columns and 'shipping_times' in df.columns:
    plt.figure()
    df.groupby('supplier_name')['shipping_times'].mean().plot(kind='bar')
    plt.title("Supplier Shipping Performance")
    plt.ylabel("Average Shipping Time")
    plt.xticks(rotation=45)
    plt.show()

# ------------------------------
# STEP 6: INSIGHTS & SUGGESTIONS
# ------------------------------

print("\n--- Suggestions to Improve Efficiency ---")

print("1. Reduce shipping time by optimizing logistics routes.")
print("2. Choose cost-effective transportation modes.")
print("3. Improve performance of slow suppliers.")
print("4. Monitor high-cost shipments and reduce expenses.")
print("5. Maintain proper inventory levels to avoid delays.")

# ------------------------------
# STEP 7: SAVE PROCESSED DATA
# ------------------------------

df.to_csv("processed_supply_chain_data.csv", index=False)

print("\nProcessed dataset saved as 'processed_supply_chain_data.csv'")
print("\nProject executed successfully!")