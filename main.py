from scraper import QuotesScraper
import pandas as pd
import json

def main():
    print("🚀 Script started successfully!")
    
    scraper = QuotesScraper()
    print("✅ Scraper object created")
    
    # Scrape quotes
    print("📄 Starting to scrape quotes...")
    quotes = scraper.scrape_quotes(max_pages=2)   # Reduced to 2 pages for testing
    
    print(f"✅ Scraping finished! Total quotes: {len(quotes)}")
    
    if len(quotes) > 0:
        print("Sample quote:", quotes[0]['text'][:100] + "...")
    
    # Save data
    import os
    os.makedirs('data', exist_ok=True)
    
    df = pd.DataFrame(quotes)
    df.to_csv('data/quotes.csv', index=False)
    print("💾 Saved to data/quotes.csv")
    
    with open('data/quotes.json', 'w', encoding='utf-8') as f:
        json.dump(quotes, f, indent=2, ensure_ascii=False)
    print("💾 Saved to data/quotes.json")
    
    print("🎉 All done!")

if __name__ == "__main__":
    main()