import requests
from bs4 import BeautifulSoup

# URL of the Flipkart search results page for Samsung mobiles
url = "https://www.flipkart.com/search?sid=tyy%2C4io&otracker=CLP_Filters&p%5B%5D=facets.brand%255B%255D%3DSAMSUNG&page="

# Send an HTTP request to the URL
count=0
names = []
prices = []
ratings = []
ratings_lst=[]
for i in range(1,15):
    temp_url=url
    temp_url=temp_url+str(i)
    response = requests.get(temp_url)

    # Parse the content of the request with BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')

    # Find the list of mobile items
    items = soup.find_all('a', attrs={"class":"CGtC98"})
    for item in items:
        number_of_ratings=item.find("span",class_="Wphh3N")
        if number_of_ratings:
            no_of_ratings=number_of_ratings.find("span")
            print(int(no_of_ratings.text.split(' Ratings')[0].replace(',', '')))
