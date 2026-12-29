"""
Project 04: Web Scraper for Headlines & Quotes

Scrapes the public practice website https://quotes.toscrape.com,
follows its Next links politely, and saves quotes to JSON and TXT.
"""

import json
import time
from collections import Counter
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "StudentLearningScraper/1.0 (educational practice)"
}
REQUEST_TIMEOUT = 10
REQUEST_DELAY = 1
MAX_PAGES = 10  # Limit the scraper to a small number of practice pages.

JSON_FILE = "quotes.json"
TEXT_FILE = "quotes.txt"


def fetch_page(session, url):
    """Fetch one page and return its HTML, handling common request errors."""
    try:
        response = session.get(
            url,
            headers=HEADERS,
            timeout=REQUEST_TIMEOUT
        )
        response.raise_for_status()
        return response.text
    except requests.exceptions.Timeout:
        print(f"Request timed out: {url}")
    except requests.exceptions.HTTPError as error:
        print(f"HTTP error while fetching {url}: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Network error while fetching {url}: {error}")
    return None


def extract_quotes(html):
    """Extract quote text, author, and tags from one HTML page."""
    soup = BeautifulSoup(html, "html.parser")
    page_quotes = []

    for quote_box in soup.select("div.quote"):
        text_element = quote_box.select_one("span.text")
        author_element = quote_box.select_one("small.author")

        # Check for missing elements before calling get_text().
        if text_element is None or author_element is None:
            continue

        tags = [
            tag.get_text(strip=True)
            for tag in quote_box.select("a.tag")
        ]

        page_quotes.append({
            "text": text_element.get_text(strip=True),
            "author": author_element.get_text(strip=True),
            "tags": tags
        })

    next_element = soup.select_one("li.next a")
    next_url = urljoin(BASE_URL, next_element["href"]) if next_element else None

    return page_quotes, next_url


def is_allowed_url(url):
    """Only follow links on the approved practice website."""
    base_host = urlparse(BASE_URL).netloc
    return urlparse(url).netloc == base_host


def scrape_quotes():
    """Scrape up to MAX_PAGES pages with a one-second delay."""
    all_quotes = []
    current_url = BASE_URL
    pages_scraped = 0

    with requests.Session() as session:
        while current_url and pages_scraped < MAX_PAGES:
            if not is_allowed_url(current_url):
                print("Stopped: found a link outside the approved practice site.")
                break

            print(f"Fetching page {pages_scraped + 1}: {current_url}")
            html = fetch_page(session, current_url)

            if html is None:
                break

            page_quotes, next_url = extract_quotes(html)
            all_quotes.extend(page_quotes)
            pages_scraped += 1

            if not next_url:
                break

            current_url = next_url

            # Wait between page requests to avoid overloading the website.
            if pages_scraped < MAX_PAGES:
                time.sleep(REQUEST_DELAY)

    return all_quotes, pages_scraped


def save_json(quotes):
    """Save all extracted quotes as UTF-8 JSON."""
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=2, ensure_ascii=False)


def save_text(quotes):
    """Save the extracted quotes in a human-readable text file."""
    with open(TEXT_FILE, "w", encoding="utf-8") as file:
        for number, quote in enumerate(quotes, start=1):
            file.write(f"{number}. {quote['text']}\n")
            file.write(f"   Author: {quote['author']}\n")
            file.write(f"   Tags: {', '.join(quote['tags']) or 'None'}\n")
            file.write("-" * 70 + "\n")


def print_summary(quotes, pages_scraped):
    """Print quote count, most frequent author, and most common tag."""
    print("\n===== Scraping Summary =====")
    print(f"Pages scraped: {pages_scraped}")
    print(f"Total quotes: {len(quotes)}")

    if not quotes:
        print("No quotes were collected. Check your internet connection and try again.")
        return

    author_counts = Counter(quote["author"] for quote in quotes)
    tag_counts = Counter(
        tag
        for quote in quotes
        for tag in quote["tags"]
    )

    most_quoted_author, author_count = author_counts.most_common(1)[0]
    print(f"Most quoted author: {most_quoted_author} ({author_count} quote(s))")

    if tag_counts:
        most_common_tag, tag_count = tag_counts.most_common(1)[0]
        print(f"Most common tag: {most_common_tag} ({tag_count} use(s))")
    else:
        print("Most common tag: No tags found")


def main():
    print("Web Scraper for Quotes")
    print(f"Source: {BASE_URL}")
    print(f"Page limit: {MAX_PAGES}")
    print("Please wait while the pages are collected...\n")

    quotes, pages_scraped = scrape_quotes()

    # Save output files even if the scraper collected no records.
    save_json(quotes)
    save_text(quotes)

    print_summary(quotes, pages_scraped)
    print(f"\nSaved JSON output to: {JSON_FILE}")
    print(f"Saved readable text to: {TEXT_FILE}")


if __name__ == "__main__":
    main()
