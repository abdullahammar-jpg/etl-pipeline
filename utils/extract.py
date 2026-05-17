import requests
from bs4 import BeautifulSoup
import pandas as pd
import datetime

def scrape_main():
    """Scrapes data from the Fashion Studio website."""
    base_url = "https://fashion-studio.dicoding.dev"
    data = []
    
    for i in range(1, 51):
        try:
            if i == 1:
                url = base_url
            else:
                url = f"{base_url}/page{i}"
                
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            cards = soup.find_all('div', class_='collection-card')
            if not cards:
                break
                
            for card in cards:
                try:
                    title_elem = card.find('h3', class_='product-title')
                    title = title_elem.text.strip() if title_elem else None
                    
                    price_elem = card.find(class_='price')
                    price = price_elem.text.strip() if price_elem else None
                    
                    details = card.find('div', class_='product-details').find_all('p', style="font-size: 14px; color: #777;")
                    
                    rating = None
                    colors = None
                    size = None
                    gender = None
                    
                    for p in details:
                        text = p.text.strip()
                        if 'Rating:' in text:
                            rating = text
                        elif 'Colors' in text:
                            colors = text
                        elif 'Size:' in text:
                            size = text
                        elif 'Gender:' in text:
                            gender = text
                            
                    data.append({
                        'Title': title,
                        'Price': price,
                        'Rating': rating,
                        'Colors': colors,
                        'Size': size,
                        'Gender': gender,
                        'timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    })
                except Exception as e:
                    print(f"Error parsing card on page {i}: {e}")
                    
        except requests.exceptions.RequestException as e:
            print(f"Failed to fetch page {i}: {e}")
            
    df = pd.DataFrame(data)
    return df
