# Extracting

import pandas as pd

data = pd.read_csv("ipl_2022_dataset.csv")

df = pd.DataFrame(data)

# Datacleaning

df.info()

df.head(10)

df.tail(10)

df.isna().sum()

df.duplicated().sum()

df = df.drop(columns=["Unnamed: 0"])

df.columns

df["TYPE"].unique()

df["2021 Squad"].unique()

df["Team"].unique()

for col in ["Player", "Base Price", "TYPE", "2021 Squad", "Team"]:
    df[col] = df[col].str.strip()

df.loc[df["COST IN ₹ (CR.)"].isna(), "Team"].value_counts(dropna=False)

cost_cols = ["COST IN ₹ (CR.)", "Cost IN $ (000)"]
df[cost_cols] = df[cost_cols].fillna(0)

df["2021 Squad"] = df["2021 Squad"].fillna("No previous squad listed")

df.head()

df.tail()

df.info()

# Counting Player by Type,Base price,Team

df["TYPE"].value_counts()

df["Base Price"].value_counts()

df["Team"].value_counts()

df["TYPE"].value_counts().rename_axis("Type").reset_index(name="Player Count")

# Grouping
cost = "COST IN ₹ (CR.)"

sold = df[df["Team"] != "Unsold"]

sold.groupby("Team")[cost].sum()

sold.groupby("Team").size()

sold.groupby("Team")[cost].mean()

sold.groupby("Team")[cost].max()

df.groupby("TYPE").size()

sold.groupby("TYPE")[cost].mean()

sold.groupby("TYPE")[cost].sum()

df.groupby("2021 Squad").size()

sold.groupby(["Team", "TYPE"]).size()

data = df.groupby("TYPE")

data2 = df.groupby("TYPE").count()

# Virtualizing

import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("ipl_2022_dataset.csv")

df = df.loc[:, ~df.columns.str.startswith("Unnamed")]
df.columns = df.columns.str.strip()

cost = "COST IN ₹ (CR.)"

df[cost] = pd.to_numeric(df[cost], errors="coerce")
sold = df[df["Team"] != "Unsold"].copy()

sns.set_theme(style="whitegrid")

top10 = sold.nlargest(10, cost)

plt.figure(figsize=(10, 6))
sns.barplot(data=top10, x=cost, y="Player")
plt.title("Top 10 Most Expensive IPL Players")
plt.xlabel("Price (₹ Crore)")
plt.ylabel("Player")
plt.tight_layout()
plt.show()

spending = sold.groupby("Team")[cost].sum().sort_values(ascending=False)

plt.figure(figsize=(12, 6))
spending.plot(kind="bar", color="steelblue")
plt.title("Total Spending by IPL Teams")
plt.ylabel("Spending (₹ Crore)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

roles = df["TYPE"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(roles, labels=roles.index, autopct="%1.1f%%",
        startangle=90)
plt.title("Player Role Distribution")
plt.show()

counts = [
    len(sold),
    (df["Team"] == "Unsold").sum()
]

plt.figure(figsize=(7, 7))
plt.pie(counts, labels=["Sold", "Unsold"],
        autopct="%1.1f%%",
        colors=["mediumseagreen", "salmon"],
        wedgeprops={"width": 0.4})
plt.title("Sold vs Unsold Players")
plt.show()

team_roles = pd.crosstab(sold["Team"], sold["TYPE"])

team_roles.plot(kind="bar", stacked=True, figsize=(12, 6))
plt.title("Player Roles by IPL Team")
plt.ylabel("Number of Players")
plt.xticks(rotation=45, ha="right")
plt.legend(title="Role")
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 5))
sns.histplot(data=sold, x=cost, bins=20, kde=True)
plt.title("Distribution of Player Prices")
plt.xlabel("Price (₹ Crore)")
plt.ylabel("Number of Players")
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
sns.stripplot(data=sold, x="TYPE", y=cost,
              jitter=0.25, alpha=0.6)
plt.title("Player Prices by Role")
plt.xlabel("Player Role")
plt.ylabel("Price (₹ Crore)")
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 5))
sns.boxplot(data=sold, x="TYPE", y=cost)
plt.title("Price Variation by Player Role")
plt.xlabel("Player Role")
plt.ylabel("Price (₹ Crore)")
plt.tight_layout()
plt.show()

average = sold.groupby("Team")[cost].mean().sort_values()

plt.figure(figsize=(10, 6))
average.plot(kind="barh", color="teal")
plt.title("Average Player Price by Team")
plt.xlabel("Average Price (₹ Crore)")
plt.tight_layout()
plt.show()