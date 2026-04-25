import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_books(url):
    print(f"Connecting to {url}...")
    
    # 1. Send a request to the website
    response = requests.get(url)
    
    # Check if the request was successful
    if response.status_code != 200:
        print("Failed to retrieve the webpage.")
        return
    
    # 2. Parse the HTML content
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 3. Find all the book containers on the page
    books = soup.find_all('article', class_='product_pod')
    
    data = []
    
    # 4. Extract data for each book
    for book in books:
        # Get the title from the <img> alt attribute
        title = book.find('img')['alt']
        
        # Get the price
        price = book.find('p', class_='price_color').text
        
        # Get the stock availability
        availability = book.find('p', class_='instock availability').text.strip()
        
        # Append to our list
        data.append({
            'Title': title,
            'Price': price,
            'Availability': availability
        })
        
    # 5. Convert the list of dictionaries into a Pandas DataFrame
    df = pd.DataFrame(data)
    
    # 6. Save the data to a CSV file
    filename = 'market_research_data.csv'
    df.to_csv(filename, index=False)
    
    print(f"Successfully scraped {len(books)} items and saved to {filename}!")

# Run the script using a sample scraping site
if __name__ == "__main__":
    target_url = 'https://books.toscrape.com/'
    scrape_books(target_url)