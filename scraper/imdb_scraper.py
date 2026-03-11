import requests
from bs4 import BeautifulSoup
import pandas as pd

headers = {
"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
"Accept-Language": "en-US,en;q=0.9",
"Accept": "text/html"
}

data = []

for start in range(1, 1001, 50):

    url = f"https://www.imdb.com/search/title/?groups=top_1000&start={start}"

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    movies = soup.select("div.lister-item")

    for movie in movies:

        title = movie.h3.a.text

        year = movie.h3.find("span", class_="lister-item-year")
        year = year.text if year else None

        rating_tag = movie.find("div", class_="ratings-imdb-rating")
        rating = rating_tag.strong.text if rating_tag else None

        data.append({
            "title": title,
            "year": year,
            "rating": rating
        })

df = pd.DataFrame(data)

df.to_csv("imdb_movies.csv", index=False)

print(len(df))

print(response.status_code)
print(response.text[:1000])