import csv
import requests
from bs4 import BeautifulSoup
from datetime import datetime


def scrape_products(url: str) -> list[dict]:
    """
    Fetches public HTML content from a webpage and extracts structured items
    (title, price, availability, and link) into a clean list of dictionaries.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) PythonWebScraper/1.0"
    }
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    items = []

    for card in soup.select("article.product_pod"):
        title_tag = card.select_one("h3 a")
        price_tag = card.select_one("p.price_color")
        stock_tag = card.select_one("p.instock.availability")

        title = title_tag["title"].strip() if title_tag and title_tag.has_attr("title") else "N/A"
        price = price_tag.get_text(strip=True) if price_tag else "N/A"
        availability = stock_tag.get_text(strip=True) if stock_tag else "Unknown"
        relative_link = title_tag["href"] if title_tag and title_tag.has_attr("href") else ""

        items.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Link": relative_link,
            "Scraped_At": datetime.now().strftime("%Y-%m-%d %H:%M")
        })

    return items


def save_to_csv(data: list[dict], filename: str = "scraped_data.csv") -> None:
    """Saves extracted records into a clean UTF-8 CSV file ready for Excel."""
    if not data:
        print("No data found to export.")
        return

    fieldnames = list(data[0].keys())
    with open(filename, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print(f"Successfully exported {len(data)} rows to {filename}")


if __name__ == "__main__":
    sample_url = "https://books.toscrape.com/"
    print(f"Scraping public sample catalog: {sample_url}")
    extracted_items = scrape_products(sample_url)
    save_to_csv(extracted_items, "scraped_catalog.csv")
