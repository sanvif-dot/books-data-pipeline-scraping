import pandas as pd

df = pd.read_csv("../datalake/bronze/books_raw.csv")

# CLEAN DATA
df_clean = df.dropna()

# convert rating text ke numeric
rating_map = {
    "One":1,
    "Two":2,
    "Three":3,
    "Four":4,
    "Five":5
}

df_clean["rating_num"] = df_clean["rating"].map(rating_map)

# save SILVER layer
df_clean.to_csv("../datalake/silver/books_clean.csv", index=False)

# GOLD layer (aggregation)
df_gold = df_clean.groupby("rating_num").agg(
    total_books=("title","count"),
    avg_price=("price","mean")
).reset_index()

df_gold.to_csv("../datalake/gold/books_summary.csv", index=False)

print(df_gold)