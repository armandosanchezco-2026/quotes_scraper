# Quotes Scraper (Python)

A small, focused Python project that scrapes quotes from https://quotes.toscrape.com, follows pagination, and saves the results into a clean CSV file.

This project demonstrates:

- HTTP requests with `requests`
- HTML parsing with `BeautifulSoup`
- Basic pagination handling
- Exporting structured data to CSV

---

## Features

- Scrapes all available pages from `quotes.toscrape.com`
- Extracts:
  - quote text
  - author name
- Automatically follows the "Next" button until no more pages remain
- Saves the final dataset into `quotes.csv`
- Clean, well‑structured and well‑commented Python code

---

## Project structure

quotes_scraper/  
├── scraper.py  
├── requirements.txt  
├── README.md  
├── .gitignore  
└── samples/  
  └── quotes_sample.csv  

---

## Installation

Clone the repository:

git clone https://github.com/armandosanchezco-2026/quotes_scraper.git
cd quotes_scraper

Create and activate a virtual environment (optional):

python -m venv venv  
source venv/bin/activate  
(Windows: venv\Scripts\activate)

Install dependencies:

pip install -r requirements.txt

---

## Usage

Run the scraper:

python scraper.py

Example output:

[INFO] Fetching page 1: https://quotes.toscrape.com  
[INFO] Found 10 quotes on this page.  
[INFO] Fetching page 2: https://quotes.toscrape.com/page/2/  
...  
[INFO] No more pages found. Scraping finished.  
[INFO] Saved 100 quotes to 'quotes.csv'.

The file `quotes.csv` will be created in the project root.

---

## Example CSV output

text,author  
"The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.",Albert Einstein  
"It is our choices, Harry, that show what we truly are, far more than our abilities.",J.K. Rowling  
"There are only two ways to live your life. One is as though nothing is a miracle. The other is as though everything is a miracle.",Albert Einstein  
...

---

## Requirements

- Python 3.9+  
- requests  
- beautifulsoup4
