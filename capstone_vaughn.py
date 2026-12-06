import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# LOAD DATA
df = pd.read_csv("data/capstone_finance.csv")
print("Shape:", df.shape)
print("\nColumn Names:")
print(df.columns)
print("\nIndustry Values:")
print(df["Industry"].value_counts())
print("\nRegion Values:")
print(df["Region"].value_counts())
print("\nLoan Status Values:")
print(df["Loan Status"].value_counts())
print("\nDuplicate Rows:")
print(df.duplicated().sum())
print("\nDescribe:")
print(df.describe(include="all"))
# CLEANING
# standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")
# remove rows missing application dates
df = df.dropna(subset=["application_date"])
# convert application date to datetime
df["application_date"] = pd.to_datetime(
    df["application_date"],
    errors="coerce"
)
# remove invalid dates
df = df.dropna(subset=["application_date"])
# fill missing regions
df["region"] = df["region"].fillna("Unknown")
# fill missing credit scores with median
df["credit_score"] = df["credit_score"].fillna(
    df["credit_score"].median()
)
# clean loan amount column
df["loan_amount"] = (
    df["loan_amount"]
      .str.replace("$", "", regex=False)
      .str.replace(",", "", regex=False)
)
df["loan_amount"] = pd.to_numeric(
    df["loan_amount"],
    errors="coerce"
)
# clean profit column
df["profit"] = (
    df["profit"]
      .str.replace("$", "", regex=False)
      .str.replace(",", "", regex=False)
      .str.replace("(", "-", regex=False)
      .str.replace(")", "", regex=False)
)
df["profit"] = pd.to_numeric(
    df["profit"],
    errors="coerce"
)
# fix industry capitalization and spacing
df["industry"] = (
    df["industry"]
      .str.strip()
      .str.title()
)
# fix spelling mistakes
df["industry"] = df["industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})
# remove duplicates
df = df.drop_duplicates()
# CLEANING CHECK
print("\nClean Shape:")
print(df.shape)
print("\nIndustry Values After Cleaning:")
print(df["industry"].value_counts())
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
print("\nDescriptive Statistics:")
print(df.describe())
# BUSINESS QUESTION 1
# Which industry received the most total loan funding?
industry_funding = (
    df.groupby("industry")["loan_amount"]
      .sum()
      .sort_values(ascending=False)
)
print("\nTotal Loan Amount by Industry:")
print(industry_funding)
plt.figure(figsize=(8, 5))
industry_funding.plot(kind="bar")
plt.title("Total Loan Funding by Industry")
plt.xlabel("Industry")
plt.ylabel("Total Loan Amount ($)")
plt.tight_layout()
plt.savefig(
    "charts/industry_funding.png",
    dpi=150,
    bbox_inches="tight"
)
plt.show()
# BUSINESS QUESTION 2
# Which industry has the highest default rate?
default_rate = (
    df.groupby("industry")["loan_status"]
      .apply(lambda x: (x == "Default").mean() * 100)
      .sort_values(ascending=False)
)
print("\nDefault Rate by Industry:")
print(default_rate)
plt.figure(figsize=(8, 5))
default_rate.plot(
    kind="bar",
    color="orange"
)
plt.title("Default Rate by Industry")
plt.xlabel("Industry")
plt.ylabel("Default Rate (%)")
plt.tight_layout()
plt.savefig(
    "charts/default_rate.png",
    dpi=150,
    bbox_inches="tight"
)
plt.show()
# BUSINESS QUESTION 3
# Is there a relationship between credit score and profit?
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="credit_score",
    y="profit"
)
plt.title("Credit Score vs Profit")
plt.xlabel("Credit Score")
plt.ylabel("Profit ($)")
plt.tight_layout()
plt.savefig(
    "charts/credit_score_profit.png",
    dpi=150,
    bbox_inches="tight"
)
plt.show()
# SAVE CLEAN DATA
df.to_csv(
    "data/clean_data.csv",
    index=False
)
print("\nCapstone Complete")
print("Clean data saved to data/clean_data.csv")