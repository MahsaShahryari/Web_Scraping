from bs4 import BeautifulSoup
import requests

url = "https://www.technolife.com/category/mobile"
response = requests.get(url)

soup = BeautifulSoup(response.content, 'html.parser')
#print(soup)
description = soup.select('h2.yekanbakh-en')
print(len(description))
for topic in description:
    print(topic.get_text())

print('*'*30)

price = soup.select('')
