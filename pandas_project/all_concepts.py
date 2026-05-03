import pandas as pd

# =====================================
# 1. DATA CREATION (NO NUMPY)
# =====================================
data = {
    "Order_ID": [1, 2, 3, 4, 5, 6],
    "Product": ["Laptop", "Phone", "Tablet", "Headphones", "Charger", "Mouse"],
    "Category": ["Electronics", "Electronics", "Electronics", "Accessories", "Accessories", "Accessories"],
    "Price": [800, 500, None, 50, 20, 15],   # None used for missing values
    "Quantity": [2, 1, 3, 5, None, 4],
    "City": ["Karachi", "Lahore", "Islamabad", "Karachi", "Lahore", "Islamabad"]
}

df = pd.DataFrame(data)

# =====================================
# 2. DATA INSPECTION
# =====================================
print(df.head())        # First rows
print(df.tail())        # Last rows
print(df.shape)         # Shape (rows, columns)
print(df.columns)       # Column names
print(df.dtypes)        # Data types
print(df.info())        # Full info
print(df.describe())    # Summary stats

# =====================================
# 3. INDEXING & SELECTION
# =====================================
# Select columns
print(df["Product"])
print(df[["Product", "Price"]])

# Select rows
print(df.loc[0])        # Label-based
print(df.iloc[0])       # Position-based

# Conditional filtering
print(df[df["Price"] > 100])
print(df[(df["City"] == "Karachi") & (df["Price"] > 50)])

# =====================================
# 4. DATA CLEANING
# =====================================
print(df.isnull().sum())   # Check missing values

# Fill missing values
df["Price"] = df["Price"].fillna(df["Price"].mean())
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].mean())

# Convert datatype
df["Quantity"] = df["Quantity"].astype(int)

# Remove duplicates
df = df.drop_duplicates()

# Rename column
df = df.rename(columns={"Price": "Unit_price"})

# =====================================
# 5. DATA MANIPULATION
# =====================================
# Create new column
df["Total"] = df["Unit_price"] * df["Quantity"]

# Apply function
df["Discount"] = df["Unit_price"].apply(lambda x: x * 0.9)

# Map values
df["Category_code"] = df["Category"].map({
    "Electronics": "E",
    "Accessories": "A"
})

# Sorting
df = df.sort_values(by="Unit_price")

# =====================================
# 6. GROUPING & AGGREGATION
# =====================================
print(df.groupby("Category")["Total"].sum())

print(df.groupby("Category").agg({
    "Total": ["sum", "mean"],
    "Quantity": "max"
}))

# =====================================
# 7. MERGING & JOINING
# =====================================
customers = pd.DataFrame({
    "Order_ID": [1, 2, 3],
    "Customer": ["Ali", "Ahmed", "Sara"]
})

# Merge (like SQL join)
merged = pd.merge(df, customers, on="Order_ID", how="left")
print(merged)

# Join (index-based)
customers = customers.set_index("Order_ID")
joined = df.join(customers, on="Order_ID")
print(joined)

# =====================================
# 8. RESHAPING
# =====================================
# Pivot table
pivot = df.pivot_table(values="Total", index="City", columns="Category", aggfunc="sum")
print(pivot)

# Melt (wide to long)
melted = pd.melt(df, id_vars=["Order_ID"], value_vars=["Unit_price", "Quantity"])
print(melted)

# =====================================
# 9. FILE HANDLING
# =====================================
# Save to CSV
df.to_csv("output.csv", index=False)

# Read CSV
new_df = pd.read_csv("output.csv")
print(new_df.head())

# =====================================
# FINAL OUTPUT
# =====================================
print("\nFinal DataFrame:\n", df)