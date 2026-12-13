import pandas as pd

# Extract: read the CSV file into a table
df = pd.read_csv("customers.csv", dtype={"phone": str})
print(df)

import pandas as pd

# Extract
df = pd.read_csv("customers.csv", dtype={"phone": str})

# Transform
df = df.drop_duplicates()                            # remove repeated rows
df["name"] = df["name"].str.strip().str.title()      # trim spaces, fix capitals
df["city"] = df["city"].str.strip().str.title()
df["amount"] = df["amount"].fillna(0)                # fill missing amount
df["phone"] = df["phone"].fillna("Unknown")          # fill missing phone

print(df)


# Mask PII: show only the last 4 digits
def mask(phone):
    if phone == "Unknown":
        return phone
    return "XXXXXX" + phone[-4:]

df["phone"] = df["phone"].apply(mask)

print(df)


# Load: save the clean data as a Parquet file
df.to_parquet("clean_customers.parquet", index=False)

# Read it back to check it saved correctly
check = pd.read_parquet("clean_customers.parquet")
print("Saved rows:", len(check))

# Load into MongoDB
from pymongo import MongoClient

import os
client = MongoClient(os.environ["MONGO_URI"])
collection = client["company"]["customers"]

collection.delete_many({})
collection.insert_many(df.to_dict("records"))
print("Rows in MongoDB:", collection.count_documents({}))