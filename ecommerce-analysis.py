import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns

#load the dataset 
df=pd.read_csv("data/ecommerce-orders.csv")
 
print(df.head())

print(df.shape)

print(df.columns)

print(df.info())

print(df.describe())

df.isnull().sum()

df=df.dropna()

df['Discount']=df['Discount'].fillna(0)

df.duplicated().sum()

df=df.drop_duplicates()

#STEP 10: Convert Date Column
#Very important for time analysis.

df['Order_Date']=pd.to_datetime(df['Order_Date'])

#STEP 11: Create New Time Columns

#Why?

#This helps you analyze:

#year-wise sales
#month-wise sales
#seasonal trends


df['Year']=df['Order_Date'].dt.year
df['Month']=df['Order_Date'].dt.month
df['Month_Name']=df['Order_Date'].dt.month_name()

#STEP 12: Start KPI Analysis (Key Metrics)
#These are the first numbers every analyst shows.

#Total Sales
total_sales=df['Sales'].sum()
print("Total_Sales: ", total_sales)

#Total Profit
total_profit=df['Profit'].sum()
print("Total_profit: ",total_profit)


#Total Orders
total_orders=df['Order_ID'].nunique()
print("Total_Orders:", total_orders)

#Total customers 
total_customers=df['Customer_ID'].nunique()
print("Total_customers: ", total_customers)

#📊 5. Main Business Analysis (Important Part)

#STEP 13: Sales by Category
category_sales=df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print(category_sales)

#STEP 14: Profit by Category
category_profit=df.groupby("Category")["Profit"].sum().sort_values(ascending=False)
print(category_profit)

#STEP 15: Top 10 Best-Selling Products
top_products=df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10)
print(top_products)

#STEP 16: Top 10 Most Profitable Products
top_profits_products=df.groupby("Product")["Profit"].sum().sort_values(ascending=False).head(10)
print(top_profits_products)

#STEP 17: Top 10 Loss-Making Products
loss_products=df.groupby("Product")["Profit"].sum().sort_values().head(10)
print(loss_products)

#STEP 18: Region-wise Sales
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print(region_sales)

#STEP 19: Region-wise Profit
region_profit = df.groupby("Region")["Profit"].sum().sort_values(ascending=False)
print(region_profit)

#STEP 20: Customer Analysis (Top Customers)
#Top 10 customers by sales
top_customers = df.groupby("Customer_Name")["Sales"].sum().sort_values(ascending=False).head(10)
print(top_customers)

#Top 10 customers by number of orders
customer_orders = df.groupby("Customer_Name")["Order_ID"].nunique().sort_values(ascending=False).head(10)
print(customer_orders)

#STEP 21: Monthly Sales Trend
monthly_sales=df.groupby("Month_Name")["Sales"].sum()
print(monthly_sales)


#STEP 22: Monthly Profit Trend
monthly_profit = df.groupby("Month")["Profit"].sum()
print(monthly_profit)

#STEP 23: Discount Impact Analysis
#Average profit by discount level

discount_profit=df.groupby('Discount')['Profit'].mean().sort_values()
print(discount_profit)

#📈 6. Data Visualization (Very Important for Portfolio)
#STEP 24: Sales by Category Bar Chart
category_sales.plot(kind="bar", figsize=(8,5))
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.show()

#STEP 25: Profit by Category Bar Chart
category_profit.plot(kind="bar",figsize=(8,5))
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.show()

#STEP 26: Top 10 Products Chart
top_products.plot(kind="bar", figsize=(12,5))
plt.title("Top 10 Best-Selling Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

#STEP 27: Monthly Sales Trend Line Chart
monthly_sales.plot(kind="line", marker="o", figsize=(10,5))
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.show()

#STEP 28: Region-wise Profit Chart
region_profit.plot(kind="bar", figsize=(8,5))
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.show()

#STEP 29: Discount vs Profit Scatter Plot
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x="Discount", y="Profit")
plt.title("Discount vs Profit")
plt.show()

