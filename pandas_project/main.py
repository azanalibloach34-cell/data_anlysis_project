import pandas as pd


df=pd.read_csv("SaleData.csv")
#print(df)


#clean data
df=df.drop_duplicates()
#df["Units"]=df["Units"].fillna(df["Units"].mean())
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df["Sale_amt"] = pd.to_numeric(df["Sale_amt"], errors="coerce")
df["Sale_amt"] = df["Sale_amt"].fillna(df["Sale_amt"].mean())

df["Unit_price"] = pd.to_numeric(df["Unit_price"], errors="coerce")
df["Unit_price"] = df["Unit_price"].fillna(df[" Unit_price"].mean())
print(df)

#basic analysis

print("total sales is:",df["Units"].sum())

print("total average  is:",df["Units"].mean())

print("Max sale is:",df["Units"].max())


#Sales by categaroy  

category_sales=df.groupby("Item")["Units"].sum()
print("sales by category")
print(category_sales)

#Best selling product

product_sales=df.groupby("Item")["Units"]
pt=product_sales.idxmax()
print("best product:",pt)


#filter high sales
#high_sales=df[(df["Units"]>1000)]
#print("high sales record:",high_sales)




#sort data 
sorted_data=df.sort_values(by="Units",ascending=False)
print("\n sorted data")
print(sorted_data)


