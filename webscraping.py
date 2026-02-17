import requests
from bs4 import BeautifulSoup

def get_tweets(max_tweets=10):
    url = f'https://x.com/search?q=healthcare&src=typed_query'
    
    response = requests.get(url)
    print(response)
    if response.status_code != 200:
        print("Failed to retrieve tweets")
        return []

    soup = BeautifulSoup(response.content, 'html.parser')
    tweets = soup.find_all('div',attrs={"class":"css-175oi2r r-18u37iz"}, limit=max_tweets)
    print(tweets)
    tweet_data = []
    for tweet in tweets:
        username = tweet.find('span', {'class': 'css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3'}).get_text(strip=True)
        content = tweet.find('div', {"class":"css-146c3p1 r-8akbws r-krxsd3 r-dnmrzs r-1udh08x r-bcqeeo r-1ttztb7 r-qvutc0 r-1qd0xha r-a023e6 r-rjixqe r-16dba41 r-bnwqim"}).get_text(strip=True)
        time = tweet.find('time')['datetime']
        tweet_data.append({
            'username': username,
            'content': content,
            'time': time
        })

    return tweet_data

# Example usage
tweets = get_tweets(max_tweets=5)

for tweet in tweets:
    print("--")
    print(f"User: {tweet['username']}")
    print(f"Tweet: {tweet['content']}")
    print(f"Created at: {tweet['time']}")
    print('-' * 50)