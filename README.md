# IMDb Movie Rating Scraper

A Python-based project to extract, process, and analyze IMDb movie ratings using official IMDb datasets.

## Project Overview

This project downloads IMDb datasets, processes movie information and ratings, and generates a CSV file containing 250 highly rated movies.

## Technologies Used

- Python
- Pandas
- IMDb Datasets
- CSV

## Features

- Downloads IMDb movie datasets.
- Extracts movie titles and release years.
- Retrieves IMDb ratings and vote counts.
- Filters and sorts movies based on ratings.
- Generates a Top 250 movie CSV output.

## Project Structure

```text
IMDb-Movie-Rating-Scraper/
│
├── imdb_scraper.py
├── imdb_top_250.csv
├── README.md
└── requirements.txt
```

## How to Run

1. Clone the repository.

```bash
git clone https://github.com/24eee007-coder/IMDb-Movie-Rating-Scraper.git
```

2. Open the project folder.

```bash
cd IMDb-Movie-Rating-Scraper
```

3. Install dependencies.

```bash
py -m pip install pandas
```

4. Run the Python file.

```bash
py imdb_scraper.py
```

5. The output will be generated as `imdb_top_250.csv`.

## Output

The generated CSV contains:

- Rank
- Movie Title
- Release Year
- IMDb Rating
- Number of Votes

**Note:** The generated list is a custom Top 250 based on IMDb dataset ratings and vote counts. It is not IMDb's official Top 250 ranking.

## Data Source

IMDb Non-Commercial Datasets: https://datasets.imdbws.com/

Dataset usage is subject to IMDb's terms and conditions.

## Author

Bharani Subramani
