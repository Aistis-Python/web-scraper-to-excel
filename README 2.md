# Web Scraper to Excel / CSV (Python)

A clean, lightweight Python web scraping script built with `requests` and `BeautifulSoup4` that extracts structured public data (product titles, prices, stock availability, and URLs) from websites and exports it directly into a clean CSV/Excel-ready table.

## Features
- **Custom Headers & Timeout Handling:** Reliable HTTP requests with error protection.
- **Structured Data Extraction:** Parses HTML elements cleanly using CSS selectors.
- **Excel-Ready Export:** Outputs UTF-8 CSV (`utf-8-sig`) with timestamps so files open cleanly in Microsoft Excel without encoding issues.

## Example Output Columns
| Title | Price | Availability | Link | Scraped_At |
| :--- | :--- | :--- | :--- | :--- |
| A Light in the Attic | £51.77 | In stock | catalogue/a-light-in-the-attic_1000/index.html | 2026-12-12 21:15 |

## How to Run
```bash
pip install requests beautifulsoup4
python web_scraper_to_excel.py
```
