# Books Data Pipeline

An end-to-end Data Engineering mini project that collects book data from http://books.toscrape.com, processes it through a data pipeline, stores it in a data warehouse, and visualizes insights using an interactive dashboard.

This project demonstrates a simplified Data Lake architecture (Bronze → Silver → Gold) along with a data visualization layer using Streamlit.

# Project Architecture

The pipeline implemented in this project:

Web Scraping
      ↓
Bronze Layer (Raw Data)
      ↓
Data Transformation (Pandas)
      ↓
Silver Layer (Clean Data)
      ↓
Gold Layer (Aggregated Data)
      ↓
SQLite Data Warehouse
      ↓
Streamlit Dashboard

# Installation

Clone the repository:

git clone https://github.com/sanvif-dot/books-data-pipeline-scraping.git

Move into the project directory:

cd books-data-pipeline

Install required dependencies:

pip install -r requirements.txt

# Running the Pipeline

1. Scrape the Data
Run the web scraping script to collect book data.
python scraper/scrape_books.py
Output file:
datalake/bronze/books_raw.csv
This dataset contains raw scraped data directly from the website.

## website for scrap
<img width="2375" height="1634" alt="image" src="https://github.com/user-attachments/assets/a9abef14-213f-4e01-a1b5-e32a4bbcf519" />


3. Transform the Data
Run the transformation process using Pandas.
python transform/transform_books.py
Output files:
datalake/silver/books_clean.csv
datalake/gold/books_summary.csv

4. Load Data into the Data Warehouse
Load the cleaned dataset into a SQLite database.
python warehouse/load_to_db.py
Output database:
books.db

5. Run the Dashboard
Start the Streamlit dashboard:
streamlit run dashboard/app.py
The dashboard will open automatically in your browser:
http://localhost:8501

# Data Transformation (Pandas)
1. Data Cleaning

Rows containing missing values are removed.

df.dropna()

Purpose:
Ensure dataset consistency
Avoid errors during aggregation

2. Convert Rating Text → Numeric

On the website, ratings are stored as text:

One
Two

They are converted into numeric values:

1
2

Using a mapping dictionary:

rating_map = {
    "One":1,
    "Two":2
}

Purpose:
Enable numerical analysis
Support statistical aggregation

3. Feature Engineering

A new column is created:

rating_num

This column contains the numeric version of the rating.

4. Data Aggregation (Gold Layer)

The dataset is aggregated by rating:

group by rating_num

Metrics generated:
- Total books per rating
- Average price per rating

This dataset is used for analytical insights and dashboards.

# Dashboard Features

1. Key Metrics
Displays high-level metrics:
- Total number of books
- Average book price
- Average rating

  <img width="1378" height="196" alt="image" src="https://github.com/user-attachments/assets/1b32a3e9-03f3-4620-9eb2-9be828c94a1f" />


2. Price Distribution
A chart showing the distribution of book prices.
Insights:
- Price range of books
- Price patterns

<img width="1555" height="830" alt="image" src="https://github.com/user-attachments/assets/ee5e1d4c-dce8-4c16-b285-09a6663cb691" />


3. Books by Rating
Displays the number of books per rating.
Insights:
- Distribution of book quality
- Popular rating levels

<img width="1507" height="858" alt="image" src="https://github.com/user-attachments/assets/7fde7b48-d697-4d58-b64f-d7900eb9d981" />


4. Interactive Filter
Users can filter books by:
- minimum rating
Purpose:
- Interactive data exploration
- Identify highly rated books

<img width="1555" height="1203" alt="image" src="https://github.com/user-attachments/assets/793874f7-e488-4d46-977e-0f04be306360" />


5. Top Expensive Books
Displays the 10 most expensive books in the dataset.
Insights:
- Premium book pricing
- Price outliers

<img width="1468" height="905" alt="image" src="https://github.com/user-attachments/assets/30f79297-af77-4d44-b656-a8fa815293e3" />


# Insights From the Dataset
Possible insights include:

- Book price distribution
- Average price by rating
- Number of highly rated books
- Most expensive books
- Relationship between rating and price

# Technologies Used

Tool        	Purpose
Python	        Programming language
Requests	    Web scraping
BeautifulSoup	HTML parsing
Pandas	        Data transformation
SQLite	        Data warehouse
Streamlit	    Data visualization

# Purpose of This Project

This project demonstrates practical skills in:

- Web scraping
- Data pipeline development
- Data transformation
- Data lake architecture
- Data warehouse loading
- Data visualization

It is designed as a portfolio project for Data Engineers and Data Analysts.
