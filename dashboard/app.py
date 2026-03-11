import streamlit as st
import pandas as pd

st.title("📚 Books Analytics Dashboard")

# Load data
df = pd.read_csv("../datalake/silver/books_clean.csv")

# =====================
# METRICS
# =====================

col1, col2, col3 = st.columns(3)

col1.metric("Total Books", len(df))
col2.metric("Average Price", round(df["price"].mean(),2))
col3.metric("Average Rating", round(df["rating_num"].mean(),2))

st.divider()

# =====================
# PRICE DISTRIBUTION
# =====================

st.subheader("Price Distribution")

st.bar_chart(df["price"])

# =====================
# BOOKS BY RATING
# =====================

st.subheader("Books by Rating")

rating_count = df.groupby("rating_num").size()

st.bar_chart(rating_count)

# =====================
# FILTER
# =====================

st.subheader("Filter Books")

rating_filter = st.slider("Minimum Rating",1,5,3)

filtered = df[df["rating_num"] >= rating_filter]

st.write("Filtered Books", filtered)

# =====================
# TOP EXPENSIVE BOOKS
# =====================

st.subheader("Top 10 Most Expensive Books")

top_books = df.sort_values("price", ascending=False).head(10)

st.dataframe(top_books)