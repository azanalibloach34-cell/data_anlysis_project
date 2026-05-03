import pandas as pd

file1=pd.DataFrame({
    "Mobiles":["Iphone","sumsung","itel","tecno","spark","infinix","redmi","realme","oppo","vivo",
               "Iphone"],
    "Sales":[230,150,20,70,None,120,90,102,170,60,110]
    
    
})



#basic anylsis
print("total sales is:",file1["Sales"].sum())
print("average sale is:",file1["Sales"].mean())
print("maximum sale is:",file1["Sales"].max())
print("minimum sale is:",file1["Sales"].min())



#groping  by product
grouped=file1.groupby("Mobiles") ["Sales"].sum()
print("\n grouped data")
print(grouped)


#best selling product
print("best_product:",grouped.idxmax())


#filter high sales

high_sales=file1[grouped["Sales"]>100]
print("high_sales=",high_sales)


#clean data
df=file1.drop_duplicates()
file1["Sales"]=file1["Sales"].fillna(file1["Sales"].mean())
print(file1)


#sort data
print(file1.sort_values(by="Sales",ascending=False))