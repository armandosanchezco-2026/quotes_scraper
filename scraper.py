import csv
import time
from typing import List, Dict, Optional

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://quotes.toscrape.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/122.0 Safari/537.36"
}


def fetch_page(url: str) -> Optional[str]:
    """
    Fetch a single page and return its HTML content as text.
    Returns None if the request fails.
    """
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code == 200:
            return response.text
        else:
            print(f"[WARN] Status code {response.status_code} for URL: {url}")
            return None
    except requests.RequestException as e:
        print(f"[ERROR] Request failed for URL: {url} -> {e}")
        return None


def parse_quotes(html: str) -> List[Dict[str, str]]:
    """
    Parse the HTML of a quotes.toscrape.com page and extract
    quote text and author into a list of dictionaries.
    """
    soup = BeautifulSoup(html, "html.parser")
    quote_elements = soup.select(".quote")

    quotes_data: List[Dict[str, str]] = []

    for q in quote_elements:
        text_el = q.select_one(".text")
        author_el = q.select_one(".author")

        if not text_el or not author_el:
            continue

        text = text_el.get_text(strip=True)
        author = author_el.get_text(strip=True)

        quotes_data.append(
            {
                "text": text,
                "author": author,
            }
        )

    return quotes_data


def find_next_page_url(html: str) -> Optional[str]:
    """
    Look for the 'Next' button and return the absolute URL
    of the next page if it exists, otherwise None.
    """
    soup = BeautifulSoup(html, "html.parser")
    next_link = soup.select_one("li.next > a")

    if not next_link or not next_link.get("href"):
        return None

    relative_url = next_link["href"]
    return BASE_URL + relative_url


def scrape_all_quotes(start_url: str) -> List[Dict[str, str]]:
    """
    Scrape all pages starting from start_url, following pagination
    until there are no more pages.
    """
    all_quotes: List[Dict[str, str]] = []
    current_url: Optional[str] = start_url

    page_number = 1

    while current_url:
        print(f"[INFO] Fetching page {page_number}: {current_url}")
        html = fetch_page(current_url)

        if html is None:
            print("[ERROR] Stopping due to fetch error.")
            break

        quotes = parse_quotes(html)
        print(f"[INFO] Found {len(quotes)} quotes on this page.")
        all_quotes.extend(quotes)

        next_url = find_next_page_url(html)
        if not next_url:
            print("[INFO] No more pages found. Scraping finished.")
            break

        current_url = next_url
        page_number += 1

        # Small delay to be polite with the server
        time.sleep(1)

    return all_quotes


def save_quotes_to_csv(quotes: List[Dict[str, str]], filename: str) -> None:
    """
    Save a list of quote dictionaries to a CSV file.
    """
    if not quotes:
        print("[WARN] No quotes to save. CSV will not be created.")
        return

    fieldnames = ["text", "author"]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(quotes)

    print(f"[INFO] Saved {len(quotes)} quotes to '{filename}'.")


def main() -> None:
    """
    Entry point for the script.
    Scrapes all quotes from quotes.toscrape.com and saves them to quotes.csv.
    """
    start_url = BASE_URL
    quotes = scrape_all_quotes(start_url)
    save_quotes_to_csv(quotes, "quotes.csv")


if __name__ == "__main__":
    main()
