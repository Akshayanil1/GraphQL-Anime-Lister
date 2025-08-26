# GraphQL-Anime-Lister

A Python-based tool that fetches anime data from the public AniList GraphQL API, filters it based on custom keywords, and stores the results in a local SQLite database.

## ✨ Core Features

- **Extract:** Fetches anime data—including titles, summaries, and scores—directly from the AniList GraphQL API.
- **Transform:** Filters the data based on customizable tags (e.g., "Isekai") and keywords (e.g., "reborn", "another world").
- **Load:** Saves the filtered data to a .csv file and then syncs it with an SQLite database using an efficient upsert operation to prevent duplicates and keep data current.

## 🛠️ Tech Stack

- **Language:** Python 3
- **API:** GraphQL (via requests)
- **Database:** SQLite3
- **Data Format:** CSV

## 🚀 Getting Started

Follow these steps to get the project running locally.

### Prerequisites

- Python 3.x
- pip

### Installation & Execution

1. Clone the repository:
   ```sh
   git clone https://github.com/Akshayanil1/GraphQL-Anime-Lister.git
   cd GraphQL-Anime-Lister
   ```

2. Install dependencies:
   *(It is highly recommended to use a Python virtual environment)*
   ```sh
   pip install requests
   ```

3. Run the data fetcher:
   This will query the API and generate `anime_list.csv`.
   ```sh
   python main.py
   ```

4. Import data into the database:
   This will create and populate `anime_database.db` from the CSV file.
   ```sh
   python importer.py
   ```

## ⚙️ Customization

You can easily customize the search parameters by modifying the lists at the top of the `main.py` file:

- `search_keywords`: A list of keywords to search for within an anime's title and summary.
- `search_tags`: A list of official AniList tags to use as the primary filter.