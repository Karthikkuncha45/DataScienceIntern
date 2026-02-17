from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# Set up Chrome options for Selenium (you can also use headless mode)
chrome_options = Options()
chrome_options.add_argument("--start-maximized")  # Open in maximized mode
# chrome_options.add_argument("--headless")  # Uncomment to run in headless mode

# Path to your ChromeDriver (ensure it's downloaded and accessible)
driver_path = "C:\Users\kunch\Downloads\chromedriver-win64.zip\chromedriver-win64"  # Update this with your driver path
service = Service(driver_path)

# Set up the driver
driver = webdriver.Chrome(service=service, options=chrome_options)

def scrape_sciencedirect(query):
    # Open ScienceDirect search page with the query
    driver.get(f"https://www.sciencedirect.com/search?qs={query}")
    
    time.sleep(3)  # Wait for the page to load completely
    
    # Find all the article elements
    articles = driver.find_elements(By.CSS_SELECTOR, "div.ResultItem")

    results = []

    for article in articles:
        title_element = article.find_element(By.CSS_SELECTOR, "h2.result-list-title")
        title = title_element.text.strip()
        
        link_element = article.find_element(By.TAG_NAME, 'a')
        link = link_element.get_attribute('href')

        summary_element = article.find_element(By.CSS_SELECTOR, "div.result-list-summary")
        summary = summary_element.text.strip()

        results.append({
            'title': title,
            'link': link,
            'summary': summary
        })

    return results

# Get the query from the user
query = input("Enter your search query: ")

# Scrape the data
data = scrape_sciencedirect(query)

# Print the results
for idx, article in enumerate(data):
    print(f"{idx + 1}. Title: {article['title']}")
    print(f"   Link: {article['link']}")
    print(f"   Summary: {article['summary']}\n")

# Close the browser after scraping
driver.quit()
