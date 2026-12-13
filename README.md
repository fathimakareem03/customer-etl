# Customer ETL Pipeline

A small learning project using made-up customer data.

## What it does
1. Extract: reads customers.csv
2. Transform: removes duplicates, fixes capital letters, fills missing values, masks phone numbers
3. Load: saves a Parquet file and inserts the records into MongoDB Atlas

## Tools
Python, Pandas, PyArrow, PyMongo, MongoDB Atlas, Bash, Git

## How to run
1. pip install pandas pyarrow pymongo
2. Set the MONGO_URI environment variable to your connection string
3. bash run.sh