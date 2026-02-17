import requests
from bs4 import BeautifulSoup
from pandas import DataFrame

def ratings_function(item):
    number_of_ratings=item.find("span",class_="Wphh3N")
    if number_of_ratings:
        no_of_ratings=number_of_ratings.find("span")
        return int(no_of_ratings.text.split(' Ratings')[0].replace(',', ''))

# URL of the Flipkart search results page for Samsung mobiles
url = "https://www.flipkart.com/search?sid=tyy%2C4io&otracker=CLP_Filters&p%5B%5D=facets.brand%255B%255D%3DSAMSUNG&page="

# Send an HTTP request to the URL
names = []
prices = []
ratings = []
for i in range(1,15):
    temp_url=url
    temp_url=temp_url+str(i)
    response = requests.get(temp_url)

    # Parse the content of the request with BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')

    # Find the list of mobile items
    items = soup.find_all('a', attrs={"class":"CGtC98"})


    # Initialize lists to hold the data
    

    for item in items:
        result=ratings_function(item)
        
        if result>1000:
            # Find the mobile name
            name_tag = item.find('div', class_='KzDlHZ')
            if name_tag:
                name = name_tag.text
                names.append(name)
            else:
                names.append('Nil')
    
        # Find the price
            price_tag = item.find('div', class_='Nx9bqj _4b5DiR')
            if price_tag:
                price = price_tag.text
                prices.append(price)
            else:
                prices.append("No review")
    
        # Find the rating
            rating_tag = item.find('div', class_='XQDdHH')
            if rating_tag:
                rating = rating_tag.text
                ratings.append(rating)
            else:
                ratings.append('No Rating')

    # Filter and display the data


print(len(names),len(prices),len(ratings))
data={"Names:":names,"Prices":prices,"Ratings":ratings}
df=DataFrame(data)
print(df.head(50))
