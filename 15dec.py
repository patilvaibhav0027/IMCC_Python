import pandas as pd
df=pd.read_csv("sales.csv")
print(df)

# --exploring and understanding datasets--

# display first 5 records
print(df.head())  #head used to display first 5 records

# displaying last 5 records
print(df.tail())  #tail used to display last 5 records

# check number of rows and columns
print("Number of rows and columns:",df.shape)

# understand column datatypes and not-null values
print(df.info())

# statistical summary of the dataset
print(df.describe())
# (for object type of data no summary will be generated)

# unique category
print("unique categories:",df["Category"].unique())

# count the occurance of each unique category
print(df["Category"].value_counts())

# --filtering and soring--

# filtering the products based on price
exp_prouduct=df[df["Price"]<100]
print("products above 100:",exp_prouduct)

# filtering based on multiple conditions
print("Multiple conditions filter:")
result=df[(df["Category"]=="Electronics") & (df["Price"]>100)]
print(result)

# sort the products by price
print("Data sorted according to hightest to lowest price:")
sorted_df=df.sort_values(by="Price",ascending=False)
print(sorted_df)

# sort based on multiple columns
sort_df=df.sort_values(by=["Category","Price"],ascending=[True,False])
print(sort_df)

# --handling missing values and duplicate data--

# calculate total sales
data={
    "Name":["rohan","harshita","chitra","rohan","ameya","chitra"],
    "Marks":[85,None,74,85,91,None],
    "Attendance":[72,56,None,85,72,None]
}
df=pd.DataFrame(data)
print(df)

# identify missing values
print(df.isnull())

# count missing values column vise
print(df.isnull().sum())

# remove records containing null values
clean_df=df.dropna()
print(clean_df)

# fill missing values
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df["Attendance"]=df["Attendance"].fillna(df["Attendance"].mean())
print(df)

# identify duplicate records
print(df.duplicated())

# remove duplicate records
df=df.drop_duplicates()
print(df)

#calculate discount and discounted price
#10% discount on all productss

df["Discount"]=df["Price"]*0.10
df["Disc_Price"]=df["Price"]-df["Discount"]
print(df[[
    "Product",
    "Price",
    "Discount",
    "Disc_Price"
]])


#Apply category specific discount
#electronics 10%
#furniture 15%
#office supplies 15%
#stationary 8%

disc_rates={
    "Electronics": 0.10
    "Furniture":0.15
    "Office Supplies": 0.15,
    "Stationary": 0.08
}
df["Discount_Rate"] = df["Category"].ma(disc_rates)
df["Final_Price"] = (df["Price"]*(1-df[["Discount_Rate"]))

print(df[[
    "Product",
    "Category",
    "Price",
    "Discount_Rate",
    "Final_Price"
]])


#calculate the revenue category wise
category_sales = df.groupby("Category")["Revenue"].sum()
print(category_qty)

#calculate total quantity sold category
category_qty = df.groupby("Category")["Quantity"].sum()
print(category_qty)

#calculate multiple aggregate values
category_report = df.groupby("Category").agg(
    Total_ord = ("OrderID", "count"),
    Total_qty = ("Quantity", "sum"),
    Total_rev = ("Revenue","sum"),
    Avg_order_revenue = ("Revenue","mean"),
    Avg_Unit_price = ("Price","mean")
)
print(category_report.round(2))


#Overall sales summary
print("Total Revenue:" , df["Revenue"].sum())
print("Total Quanity sold", df["Quantity"].sum())
print("Average revenue per order: ", df["Revenue"].mean())
print("Highest order revenue:", df["Revenue"].max())
print("Lowest order revenue:", df["Revenue"].min())
print("Total orders:", df["Order_ID"].count())

#--------------------------------------------------------------------------------------------------------------------
#-------COMBINING DATASETS - concat and merge----------------

#coucatenating dataframes
group1-pd.DataFrame({
    "Name":["Swara", "Bharat"],
    "Marks": [85,78]
})

group2-pd.DataFrame({
    "Name":["Charu", "Dev"],
    "Marks": [65,95]
})

combined=pd.concat(
    [group1, group2],
    ignore_index =TRUE
)
print(combined)


#
#--------------------------------------------------------------------------------------------------------------------