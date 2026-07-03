import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("apple_products.csv")

print(df.shape)

# 0 Removing unnessesary columns
df.drop(columns=["Product URL", "Upc"], inplace=True)

# 1 handling null valus
blankvalues = df.isnull().sum().sum()

if blankvalues > 0:
    df.dropna(inplace=True)


# 2 handling duplicates

df.drop_duplicates(inplace=True)


# 3 type casting

df["Ram"] = df["Ram"].str.replace(" GB", "")
df["color"] = df["Product Name"].apply(lambda x: x[x.index("(") : x.index(",")])
df["color"] = df["color"].str.replace("(", "")
df["Product Name"] = df["Product Name"].apply(lambda x: x[: x.index("(")])
print(df.head())
df["Ram"] = df["Ram"].astype(int)

# hadling categirical values

df["Brand"] = pd.get_dummies(df["Brand"], dtype=int)


# 4 handling outlier

print(df.describe())

data = [
    df["Sale Price"],
    df["Mrp"],
]

plt.boxplot(data)
plt.show()
cols = ["Sale Price", "Mrp", "Number Of Ratings"]

for col in cols:
    sale_q1 = df[col].quantile(0.25)
    sale_q3 = df[col].quantile(0.75)
    sales_IQR = sale_q3 - sale_q1

    print(sales_IQR)

    sale_upperbond = sale_q3 + (1.5 * sales_IQR)
    sale_lowerbond = sale_q1 - (1.5 * sales_IQR)

    df = df[(df[col] <= sale_upperbond) | (df[col] >= sale_lowerbond)]
    df = df.reset_index(drop=True)


#  5 Feature scaling

feature_cols = [
    "Sale Price",
    "Mrp",
    "Number Of Ratings",
    "Discount Percentage",
    "Number Of Reviews",
    "Star Rating",
    "Ram",
]

for col in feature_cols:
    df[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())

print(df.head(10))

df.to_excel("apple_prodect.xlsx", index=False)
