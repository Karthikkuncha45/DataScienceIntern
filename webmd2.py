import requests
from bs4 import BeautifulSoup
def scrape_sciencedirect(query):
    url = f"https://www.sciencedirect.com/search?qs={query}"
    headers = {"User-Agent": "Mozilla/5.0"}
    proxies = {"http": "http://your_proxy:port", "https": "http://your_proxy:port"}

    response = requests.get(url, headers=headers, proxies=proxies)
    soup = BeautifulSoup(response.text, 'html.parser')

    articles = soup.find_all('div', class_='ResultItem')
    results = []

    for article in articles:
        title = article.find('h2', class_='result-list-title').text.strip()
        link = 'https://www.sciencedirect.com' + article.find('a')['href']
        summary = article.find('div', class_='result-list-summary').text.strip()
        results.append({'title': title, 'link': link, 'summary': summary})

    return results

query = "eye-care"
data = scrape_sciencedirect(query)

for idx, article in enumerate(data):
    print(f"{idx+1}. Title: {article['title']}")
    print(f"   Link: {article['link']}")
    print(f"   Summary: {article['summary']}\n")
