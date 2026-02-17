import requests
from bs4 import BeautifulSoup
import time

def direct(url):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            tweets=soup.find_all("li",attrs={"class":"letter u-display-inline-block"})
            return tweets
        else:
            return "Failed to retrieve data"
    except requests.exceptions.RequestException as e:
        time.sleep(5)
        return f"Error: {str(e)}"

url = "https://www.sciencedirect.com"

data = direct(url)

print(data)

