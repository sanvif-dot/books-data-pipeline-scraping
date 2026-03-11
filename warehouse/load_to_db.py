import pandas as pd
import sqlite3

df = pd.read_csv("../datalake/silver/books_clean.csv")

conn = sqlite3.connect("books.db")

df.to_sql(
    "books",
    conn,
    if_exists="replace",
    index=False
)

print("Data loaded to warehouse")