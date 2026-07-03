import pandas as pd
import numpy as np

df=pd.read_csv("apple_products.csv")
df.dropna(inplace=True)
df.drop_duplicates()
df.drop(columns={"Product URL","Upc"},inplace=True)

df["Product Name"]=df["Product Name"].astype(str)
df["Product Name"]=df["Product Name"].str.replace("APPLE","")

# print(df)

def Product_storage(a):
    return a[a.index(","):a.index(")")]


def Product_color(a):
    return a[a.index("("):a.index(",")]

def Product_name(a):
    return a[:a.index("(")]


df["Product_storage(GB)"]=df["Product Name"].apply(Product_storage)
df["Product_color"]=df["Product Name"].apply(Product_color)
df["Product Name"]=df["Product Name"].apply(Product_name)


df["Product_storage(GB)"]=df["Product_storage(GB)"].str.replace(",","")
df["Product_storage(GB)"]=df["Product_storage(GB)"].str.replace("GB","")
df["Product_color"]=df["Product_color"].str.replace("(","")
df["Product_storage(GB)"]=pd.to_numeric(df["Product_storage(GB)"])

df["Product_storage(GB)"]=df["Product_storage(GB)"].fillna(df["Product_storage(GB)"].mode())

df["Ram"]=df["Ram"].str.replace("GB","")


print(df)
print(df.info())
df.to_csv("iphonepreprossed.csv")