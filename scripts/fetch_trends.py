import json
import os
import random

# Configuration
OUTPUT_FILE = "data/recommendations.jsonl"
DRESS_CODES = ["Casual", "Formal", "Party", "Wedding"]
SOURCES = ["Myntra", "Zara", "Amazon"]
CATEGORIES = ["Clothing", "Accessory", "Hairstyle"]

# Mock Data Generation (Simulating Fetching)
# In a real scenario, this would specific scraping logic (BeautifulSoup/Selenium) 
# for each source, which often requires complex handling of anti-bots.
# For this demo, we use curated high-quality mock data to ensure the app works.

MOCK_ITEMS = {
    "Casual": {
        "Clothing": [
            {"name": "Oversized Cotton T-shirt", "brand": "Zara", "price": 1290, "currency": "INR", "source": "Zara", "image": "https://images.unsplash.com/photo-1576566588028-4147f3842f27?auto=format&fit=crop&q=80&w=800"},
            {"name": "Slim Fit Blue Jeans", "brand": "Levis", "price": 2499, "currency": "INR", "source": "Amazon", "image": "https://images.unsplash.com/photo-1542272454315-4c01d7abdf4a?auto=format&fit=crop&q=80&w=800"},
            {"name": "Floral Summer Dress", "brand": "DressBerry", "price": 899, "currency": "INR", "source": "Myntra", "image": "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?auto=format&fit=crop&q=80&w=800"}
        ],
        "Accessory": [
            {"name": "Canvas Tote Bag", "brand": "H&M", "price": 1499, "currency": "INR", "source": "Myntra", "image": "https://images.unsplash.com/photo-1544816155-12df9643f363?auto=format&fit=crop&q=80&w=800"},
            {"name": "White Sneakers", "brand": "Puma", "price": 3999, "currency": "INR", "source": "Amazon", "image": "https://images.unsplash.com/photo-1560769629-975ec94e6a86?auto=format&fit=crop&q=80&w=800"}
        ],
        "Hairstyle": [
            {"name": "Messy Bun", "brand": "StyleGuide", "price": 0, "currency": "INR", "source": "StyleSense", "image": "https://images.unsplash.com/photo-1583336137348-82bc11c031ea?auto=format&fit=crop&q=80&w=800"},
            {"name": "Beach Waves", "brand": "StyleGuide", "price": 0, "currency": "INR", "source": "StyleSense", "image": "https://images.unsplash.com/photo-1522337660859-02fbefca4702?auto=format&fit=crop&q=80&w=800"}
        ]
    },
    "Formal": {
        "Clothing": [
            {"name": "Structured Blazer", "brand": "Zara", "price": 5990, "currency": "INR", "source": "Zara", "image": "https://images.unsplash.com/photo-1594938298603-c8148c472f81?auto=format&fit=crop&q=80&w=800"},
            {"name": "Crisp White Shirt", "brand": "Van Heusen", "price": 1899, "currency": "INR", "source": "Myntra", "image": "https://images.unsplash.com/photo-1598033129183-c4f50c736f10?auto=format&fit=crop&q=80&w=800"},
            {"name": "Trousers", "brand": "Marks & Spencer", "price": 2999, "currency": "INR", "source": "Amazon", "image": "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?auto=format&fit=crop&q=80&w=800"}
        ],
        "Accessory": [
            {"name": "Minimalist Watch", "brand": "Daniel Wellington", "price": 9999, "currency": "INR", "source": "Amazon", "image": "https://images.unsplash.com/photo-1524805444758-089113d48a6d?auto=format&fit=crop&q=80&w=800"},
            {"name": "Leather Laptop Bag", "brand": "Hidesign", "price": 8500, "currency": "INR", "source": "Myntra", "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?auto=format&fit=crop&q=80&w=800"}
        ],
        "Hairstyle": [
            {"name": "Sleek Low Pony", "brand": "StyleGuide", "price": 0, "currency": "INR", "source": "StyleSense", "image": "https://images.unsplash.com/photo-1519699047748-40baea614fee?auto=format&fit=crop&q=80&w=800"},
            {"name": "Clean Bob", "brand": "StyleGuide", "price": 0, "currency": "INR", "source": "StyleSense", "image": "https://images.unsplash.com/photo-1605497788044-5a32c7078486?auto=format&fit=crop&q=80&w=800"}
        ]
    },
    "Party": {
        "Clothing": [
            {"name": "Sequin Mini Dress", "brand": "Zara", "price": 4990, "currency": "INR", "source": "Zara", "image": "https://images.unsplash.com/photo-1566174053879-31528523f8ae?auto=format&fit=crop&q=80&w=800"},
            {"name": "Velvet Blazer", "brand": "Raymond", "price": 6999, "currency": "INR", "source": "Myntra", "image": "https://images.unsplash.com/photo-1507679799987-c73779587ccf?auto=format&fit=crop&q=80&w=800"}
        ],
        "Accessory": [
            {"name": "Statement Earrings", "brand": "Accessory", "price": 999, "currency": "INR", "source": "Myntra", "image": "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?auto=format&fit=crop&q=80&w=800"},
            {"name": "Clutch Bag", "brand": "Aldo", "price": 4500, "currency": "INR", "source": "Amazon", "image": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&q=80&w=800"}
        ],
        "Hairstyle": [
            {"name": "Hollywood Waves", "brand": "StyleGuide", "price": 0, "currency": "INR", "source": "StyleSense", "image": "https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&q=80&w=800"},
            {"name": "High Ponytail", "brand": "StyleGuide", "price": 0, "currency": "INR", "source": "StyleSense", "image": "https://images.unsplash.com/photo-1647416410148-774f4c75945d?auto=format&fit=crop&q=80&w=800"}
        ]
    },
     "Wedding": {
        "Clothing": [
            {"name": "Embroidered Lehenga", "brand": "Sabyasachi (Inspired)", "price": 45990, "currency": "INR", "source": "Myntra", "image": "https://images.unsplash.com/photo-1583391733958-84b25aae252e?auto=format&fit=crop&q=80&w=800"},
            {"name": "Silk Saree", "brand": "Nalli", "price": 12999, "currency": "INR", "source": "Amazon", "image": "https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&q=80&w=800"}
        ],
        "Accessory": [
            {"name": "Jhumkas", "brand": "Tanishq", "price": 25000, "currency": "INR", "source": "Myntra", "image": "https://images.unsplash.com/photo-1631015699757-1907cb5cf398?auto=format&fit=crop&q=80&w=800"},
            {"name": "Potli Bag", "brand": "FabIndia", "price": 1500, "currency": "INR", "source": "Myntra", "image": "https://images.unsplash.com/photo-1563283282-36336582531d?auto=format&fit=crop&q=80&w=800"}
        ],
        "Hairstyle": [
            {"name": "Floral Bun", "brand": "StyleGuide", "price": 0, "currency": "INR", "source": "StyleSense", "image": "https://images.unsplash.com/photo-1505298132924-43403248384b?auto=format&fit=crop&q=80&w=800"},
            {"name": "Gajra Braid", "brand": "StyleGuide", "price": 0, "currency": "INR", "source": "StyleSense", "image": "https://images.unsplash.com/photo-1519766400793-1ddbde053229?auto=format&fit=crop&q=80&w=800"}
        ]
    }
}

def ensure_data_dir():
    if not os.path.exists('data'):
        os.makedirs('data')
        print(f"Created data directory: {os.path.abspath('data')}")

def fetch_and_store_trends():
    ensure_data_dir()
    
    print("Fetching trending items for all dress codes...")
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        for dress_code in DRESS_CODES:
            print(f"Processing {dress_code}...")
            
            # Simulate "fetching" by picking random items from our mock database
            # In a real app, this is where we would call internal scraping functions
            
            if dress_code in MOCK_ITEMS:
                categories = MOCK_ITEMS[dress_code]
                for cat, items in categories.items():
                    # Pick 1-2 items per category to simulate "trending now"
                    selected_items = items # Take all for now, or random.sample(items, k=min(len(items), 2))
                    
                    for item in selected_items:
                        record = item.copy()
                        record['dress_code'] = dress_code
                        record['category'] = cat
                        record['type'] = cat # Duplicate for clarity
                        
                        # Add a fake "buy link" if not present
                        if 'link' not in record:
                             query = record['name'].replace(' ', '+')
                             source = record['source'].lower()
                             
                             if source == 'zara':
                                 record['link'] = f"https://www.zara.com/in/en/search?searchTerm={query}&section=WOMAN"
                             elif source == 'amazon':
                                 record['link'] = f"https://www.amazon.in/s?k={query}"
                             elif source == 'myntra':
                                 record['link'] = f"https://www.myntra.com/{record['name'].replace(' ', '-').lower()}?rawQuery={query}"
                             else:
                                 record['link'] = "#"
                        
                        # Write as JSON line
                        f.write(json.dumps(record) + '\n')
            
    print(f"Successfully generated trends in {OUTPUT_FILE}")

if __name__ == "__main__":
    fetch_and_store_trends()
