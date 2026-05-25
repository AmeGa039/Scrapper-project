import requests
from bs4 import BeautifulSoup
import json

url = "https://pcworld.al/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(response.text, "html.parser")

articles = []

# Get all links (most reliable method for this site)
for a in soup.find_all("a"):
    title = a.get_text(strip=True)
    link = a.get("href")

    # Skip useless links
    if not title or len(title) < 15:
        continue

    if not link:
        continue

    # Make full URL if needed
    if link.startswith("/"):
        link = "https://pcworld.al" + link

    # Avoid duplicates
    if any(x["title"] == title for x in articles):
        continue

    articles.append({
        "title": title,
        "link": link,
        "image": "",
        "date": "Unknown",
        "category": "Tech"
    })

# Keep only first 20
articles = articles[:20]

print("\nARTICLES FOUND:\n")
for a in articles:
    print("-", a["title"])

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(articles, f, indent=2, ensure_ascii=False)

print(f"\nSaved {len(articles)} articles to data.json")