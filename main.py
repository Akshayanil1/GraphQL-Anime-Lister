import requests
import json
import csv

# The URL for the API endpoint
url = "https://graphql.anilist.co"

# --- You can customize these keywords ---
search_keywords = [
    "reborn",
    "rebirth",
    "isekai",
    "transmigration",
    "reincarnation",
    "another world",
    "summoned"
]

# --- You can customize these tags ---
search_tags = ["Isekai", "Reincarnation"]

def get_anime_by_tag(tag, page):
    """Sends a request to the AniList API for a specific tag and page."""
    
    query = """
    query ($page: Int, $perPage: Int, $tag: String) {
      Page(page: $page, perPage: $perPage) {
        pageInfo {
          hasNextPage
        }
        media(tag: $tag, type: ANIME, sort: POPULARITY_DESC) {
          title {
            english
            romaji
          }
          description(asHtml: false)
          meanScore # NEW: We are now asking the API for the mean score.
        }
      }
    }
    """
    
    variables = {
        'tag': tag,
        'page': page,
        'perPage': 50
    }

    try:
        response = requests.post(url, json={'query': query, 'variables': variables})
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

def main():
    """Main function to run the anime search and save to a CSV file."""
    
    with open('anime_list.csv', 'w', newline='', encoding='utf-8') as csvfile:
        # NEW: Added 'Score' to our list of column headers.
        fieldnames = ['Title', 'Summary', 'Score']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        found_anime_titles = set()
        print("Starting the search for anime...")
        
        for tag in search_tags:
            print(f"\nSearching for anime with tag: '{tag}'...")
            current_page = 1
            
            while True:
                data = get_anime_by_tag(tag, current_page)
                
                if not data:
                    break

                anime_list = data['data']['Page']['media']
                
                for anime in anime_list:
                    title = anime['title']['english'] if anime['title']['english'] else anime['title']['romaji']
                    summary = anime['description']
                    # NEW: Get the score. If the score is not available (None), default to 0.
                    score = anime['meanScore'] if anime['meanScore'] else 0
                    
                    full_text = title.lower()
                    if summary:
                        full_text += " " + summary.lower()

                    if any(keyword in full_text for keyword in search_keywords):
                        if title not in found_anime_titles:
                            # NEW: Add the score to the dictionary we are writing to the CSV.
                            writer.writerow({'Title': title, 'Summary': summary, 'Score': score})
                            
                            print(f"  -> Found and wrote to CSV: {title} (Score: {score})")
                            
                            found_anime_titles.add(title)

                if not data['data']['Page']['pageInfo']['hasNextPage']:
                    print(f"Reached the last page for Tag: '{tag}'.")
                    break
                
                current_page += 1
                
    print(f"\nFinished searching for anime. Your data has been saved to 'anime_list.csv'")

if __name__ == "__main__":
    main()