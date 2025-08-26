import sqlite3
import csv

# --- Configuration ---
CSV_FILE = 'anime_list.csv'
DB_FILE = 'anime_database.db'
TABLE_NAME = 'anime'

def import_csv_to_db():
    """
    Reads data from a CSV and upserts it into an SQLite database.
    - 'Upsert' means it will UPDATE existing records and INSERT new ones.
    """
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()

        # --- Create Table ---
        # NEW: Added 'score INTEGER' to our table definition.
        print(f"Ensuring table '{TABLE_NAME}' exists with correct schema...")
        cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT UNIQUE,
            summary TEXT,
            score INTEGER 
        )
        ''')

        # --- Read CSV and Upsert Data ---
        print(f"Reading data from '{CSV_FILE}' to sync with database...")
        with open(CSV_FILE, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            
            # Convert reader to a list to easily count total rows for progress.
            rows = list(reader)
            total_rows = len(rows)
            print(f"Found {total_rows} records in CSV to process.")

            for i, row in enumerate(rows):
                # NEW: This is the powerful "UPSERT" command.
                # It tries to INSERT. If it finds a CONFLICT on the 'title' column...
                # ...it will UPDATE the specified fields for that existing row.
                # 'excluded.summary' refers to the summary from the new data we're trying to insert.
                cursor.execute(f'''
                INSERT INTO {TABLE_NAME} (title, summary, score) 
                VALUES (?, ?, ?)
                ON CONFLICT(title) DO UPDATE SET
                    summary = excluded.summary,
                    score = excluded.score;
                ''', (row['Title'], row['Summary'], row['Score']))

                # Print progress every 25 rows to keep the console clean.
                if (i + 1) % 25 == 0:
                    print(f"  Processed {i + 1}/{total_rows}...")

        conn.commit()

        cursor.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}")
        final_total = cursor.fetchone()[0]
        
        print("\n--- Sync Complete ---")
        print(f"Database is up to date. Total records in database: {final_total}")

    except FileNotFoundError:
        print(f"Error: The file '{CSV_FILE}' was not found.")
        print("Please run 'python main.py' first to generate the CSV file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    import_csv_to_db()