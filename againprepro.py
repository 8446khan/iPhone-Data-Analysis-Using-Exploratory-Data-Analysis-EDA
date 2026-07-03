import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("apple_products.csv")
df.drop(columns={"Product URL", "Upc"}, inplace=True)


def brandName(x):
    return x[: x.index("(")]


def brandcolor(x):
    return x[x.index("(") : x.index(",")]


def brandRom(x):
    return x[x.index(",") : x.index("GB")]


df["Rom(GB)"] = df["Product Name"].apply(brandRom)
df["Color"] = df["Product Name"].apply(brandcolor)
df["Product Name"] = df["Product Name"].apply(brandName)


df["Color"] = df["Color"].str.replace("(", "")
df["Rom(GB)"] = df["Rom(GB)"].str.replace(",", "")
df["Ram(GB)"] = df["Ram"].str.replace("GB", "")

df.drop(columns={"Ram"}, inplace=True)

df["Ram(GB)"] = df["Ram(GB)"].astype("int")
df["Rom(GB)"] = df["Rom(GB)"].astype("int")


print(df.info())
print(df.head(20))

df.to_csv("againprepro.csv")
