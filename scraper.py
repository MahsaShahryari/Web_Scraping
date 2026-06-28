import requests
from bs4 import BeautifulSoup


BASE_URL = "https://www.technolife.com/category/mobile"


def get_products():

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(BASE_URL, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    items = soup.select("div.product-card")

    for item in items:

        # title
        title = item.select_one("h2")
        title = title.get_text(strip=True) if title else "No title"

        # price
        price = item.select_one("span")
        price = price.get_text(strip=True) if price else "No price"

        # image
        img = item.select_one("img")
        img = img["src"] if img else ""

        # link
        link = item.select_one("a")
        link = "https://www.technolife.com" + link["href"] if link else ""

        # stars 
        stars = item.select_one("span.star")
        stars = stars.get_text(strip=True) if stars else "No rating"

        products.append({
            "title": title,
            "price": price,
            "image": img,
            "link": link,
            "stars": stars
        })

    return products