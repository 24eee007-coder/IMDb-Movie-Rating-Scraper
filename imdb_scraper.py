
"""
IMDb Top 250 Movie Dataset Extractor
Using Official IMDb Datasets
"""

import os
import gzip
import urllib.request
import pandas as pd

BASICS_URL = "https://datasets.imdbws.com/title.basics.tsv.gz"
RATINGS_URL = "https://datasets.imdbws.com/title.ratings.tsv.gz"

BASICS_FILE = "title.basics.tsv.gz"
RATINGS_FILE = "title.ratings.tsv.gz"

OUTPUT_FILE = "imdb_top_250.csv"


def download_file(url, filename):

    if os.path.exists(filename):
        print(filename, "already downloaded.")
        return

    print("Downloading:", filename)

    urllib.request.urlretrieve(url, filename)

    print("Download completed:", filename)


def main():

    print("IMDb Movie Rating Project Started")

    download_file(BASICS_URL, BASICS_FILE)
    download_file(RATINGS_URL, RATINGS_FILE)

    print("\nLoading movie ratings...")

    ratings = pd.read_csv(
        RATINGS_FILE,
        sep="\t",
        compression="gzip",
        na_values=["\\N"]
    )

    print("Loading movie details...")

    basics = pd.read_csv(
        BASICS_FILE,
        sep="\t",
        compression="gzip",
        na_values=["\\N"],
        usecols=[
            "tconst",
            "titleType",
            "primaryTitle",
            "startYear"
        ]
    )

    print("Filtering movies...")

    movies = basics[
        basics["titleType"] == "movie"
    ]

    merged = pd.merge(
        movies,
        ratings,
        on="tconst"
    )

    merged = merged[
        merged["numVotes"] >= 25000
    ]

    merged = merged.sort_values(
        by=["averageRating", "numVotes"],
        ascending=[False, False]
    )

    top250 = merged.head(250).copy()

    top250.insert(
        0,
        "Rank",
        range(1, len(top250) + 1)
    )

    top250 = top250.rename(columns={
        "primaryTitle": "Title",
        "startYear": "Year",
        "averageRating": "IMDb Rating",
        "numVotes": "Votes"
    })

    result = top250[
        ["Rank", "Title", "Year", "IMDb Rating", "Votes"]
    ]

    result.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nScraping / Extraction Completed!")
    print("Total Movies:", len(result))
    print("Output:", OUTPUT_FILE)

    print("\nTop 10 Movies:")
    print(result.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
