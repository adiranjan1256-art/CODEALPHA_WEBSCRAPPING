import requests
from bs4 import BeautifulSoup
import time
import json
from tqdm import tqdm
from urllib.parse import urljoin

class QuotesScraper:
    def __init__(self, base_url="https://quotes.toscrape.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def get_page(self, url):
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.text, 'lxml')
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None

    def scrape_quotes(self, max_pages=10):
        quotes = []
        url = self.base_url
        
        for page in tqdm(range(1, max_pages + 1), desc="Scraping pages"):
            soup = self.get_page(url)
            if not soup:
                break
                
            for quote in soup.select('div.quote'):
                quote_data = {
                    'text': quote.select_one('span.text').text.strip('"'),
                    'author': quote.select_one('small.author').text,
                    'author_link': urljoin(self.base_url, quote.select_one('a')['href']) if quote.select_one('a') else None,
                    'tags': [tag.text for tag in quote.select('a.tag')]
                }
                quotes.append(quote_data)
            
            # Next page
            next_page = soup.select_one('li.next a')
            if not next_page:
                break
            url = urljoin(self.base_url, next_page['href'])
            
            time.sleep(1)  # Be respectful
        
        return quotes

    def get_author_details(self, author_url):
        if not author_url:
            return {}
        soup = self.get_page(author_url)
        if not soup:
            return {}
        
        return {
            'born_date': soup.select_one('.author-born-date').text if soup.select_one('.author-born-date') else None,
            'born_location': soup.select_one('.author-born-location').text if soup.select_one('.author-born-location') else None,
            'description': soup.select_one('.author-description').text.strip() if soup.select_one('.author-description') else None
        }