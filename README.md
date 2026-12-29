# Web Scraper for Headlines & Quotes

## Project 04 – Python Programming

This project uses **Requests** and **BeautifulSoup** to collect quotes from the public practice website [Quotes to Scrape](https://quotes.toscrape.com/). It extracts each quote's text, author, and tags, follows the website's Next link, and saves the collected data in JSON and readable text files.

> The learner guide specifically recommends `quotes.toscrape.com` as the safe practice source. This project uses that source rather than scraping an unrelated news website.

## Features

- Sends HTTP requests with a descriptive User-Agent header.
- Uses a 10-second request timeout and checks HTTP status codes.
- Parses HTML with BeautifulSoup.
- Uses CSS selectors to extract quote text, author, and tags.
- Checks that required HTML elements exist before extracting text.
- Follows the Next link across multiple pages.
- Waits one second between page requests.
- Restricts followed links to the approved practice website.
- Stops after a maximum of 10 pages to keep the exercise small.
- Handles timeout, HTTP, and other request errors.
- Saves results to `quotes.json` and `quotes.txt`.
- Prints the total quote count, most quoted author, and most common tag.

## Requirements

- Python 3.9 or newer
- Internet connection
- `requests`
- `beautifulsoup4`

## Project files

- `scraper.py` — complete web-scraping program.
- `requirements.txt` — Python packages required by the project.
- `README.md` — project description and instructions.

The program creates these output files when it runs:

- `quotes.json` — structured quote data.
- `quotes.txt` — readable quote report.

## Setup

### 1. Open the project folder

Open a terminal in the folder containing `scraper.py`.

### 2. Create a virtual environment (recommended)

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

You can also install the packages directly:

```bash
pip install requests beautifulsoup4
```

### 4. Run the scraper

```bash
python scraper.py
```

If your system uses `python3`, run:

```bash
python3 scraper.py
```

When the program finishes, check the project folder for `quotes.json` and `quotes.txt`.

## How it works

1. Requests downloads the practice website's HTML.
2. BeautifulSoup parses the HTML.
3. The selector `div.quote` locates each quote container.
4. `span.text` provides the quote, `small.author` provides the author, and `a.tag` provides the tags.
5. The scraper finds `li.next a` and follows the next page.
6. A one-second pause is used between requests.
7. The collected records are written to JSON and text files.
8. A summary reports the number of quotes, most quoted author, and most common tag.

## Example JSON structure

The actual quotes are collected from the website when you run the program. Each record has this structure:

```json
[
  {
    "text": "Quote text collected from the practice website",
    "author": "Author name",
    "tags": ["tag-one", "tag-two"]
  }
]
```

## Politeness and responsible scraping

- This exercise uses the practice site `quotes.toscrape.com`, which is provided for scraping practice.
- Before scraping any other website, read its terms of service and `robots.txt`.
- Do not scrape personal data or pages that require login.
- Keep requests slow; this project waits one second between pages.
- The scraper uses a timeout and a maximum page limit.
- Do not increase the request rate or page limit in a way that overloads a website.

## Testing checklist

1. Install the packages using `pip install -r requirements.txt`.
2. Run `python scraper.py` while connected to the internet.
3. Confirm that the terminal displays the number of pages and quotes collected.
4. Confirm that `quotes.json` is created and contains quote, author, and tag fields.
5. Confirm that `quotes.txt` is created and is readable.
6. Confirm that the summary displays the most quoted author and most common tag when data is available.
7. Disconnect from the internet and run again; the program should show a helpful network error instead of crashing.
8. Review the code to confirm there is a delay between page requests.

## Troubleshooting

**`ModuleNotFoundError: No module named 'requests'` or `bs4`**

Install the dependencies:

```bash
pip install -r requirements.txt
```

**Connection or timeout error**

Check your internet connection and try again later. The source website may be temporarily unavailable.

**No quotes collected**

The website's HTML structure may have changed, or the request may have failed. Check the selectors in `extract_quotes()` and the terminal error message.

## Source

- Practice website: https://quotes.toscrape.com/
- The website is used as the scraping practice source specified in the InternCircle Project 04 learner guide.
