import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("apple_products.csv")


df.drop(columns={"Product URL", "Upc", "Product Name"}, inplace=True)
df.dropna(inplace=True)
print(df.head(10))
# print(df.head(10))

# Q_1 what are the top 10 highest rated iphone

top_10_highest_rated = df.sort_values("Star Rating", ascending=False).head(10)
print(top_10_highest_rated)

plt.figure(figsize=(10, 5))
plt.barh(top_10_highest_rated["Product Name"], top_10_highest_rated["Star Rating"])
plt.tight_layout()
plt.show()


# Q1 which iphone has highest no of review

high_no_of_review = df.sort_values("Number Of Reviews", ascending=False).head(10)
print(high_no_of_review)

plt.figure(figsize=(10, 5))
plt.barh(high_no_of_review["Product Name"], high_no_of_review["Number Of Reviews"])
plt.title("Review Report")
plt.xlabel("Review per iphone")
plt.ylabel("Name of iphone")
plt.tight_layout()
plt.show()


# Q3 what is relationship between sales price and number of rating

plt.scatter(df["Number Of Ratings"], df["Sale Price"], marker="D", alpha=0.7)
plt.grid(True, linestyle="--")
plt.xlabel("Number Of Ratings")
plt.ylabel("Sale Price")
plt.title("Sale and Rating report")
plt.show()
