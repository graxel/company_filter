import urllib.request
import re
import csv
import time
import random
import json

# URL for Crypto/Blockchain companies
BASE_URL = "https://www.builtinnyc.com/companies/type/blockchain-crypto-companies?page={}"

def fetch_page(page_num):
    url = BASE_URL.format(page_num)
    print(f"Fetching page {page_num}...")
    try:
        req = urllib.request.Request(
            url, 
            data=None, 
            headers={
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            }
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            if response.getcode() != 200:
                print(f"Failed to fetch page {page_num}: Status {response.getcode()}")
                return []
            content = response.read().decode('utf-8')
            
            # Method 1: JSON-LD extraction (High quality)
            json_ld_matches = re.findall(r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL)
            cleaned = []
            
            for script_content in json_ld_matches:
                if 'itemListElement' in script_content:
                    try:
                        data = json.loads(script_content)
                        items = []
                        if '@graph' in data:
                            for node in data['@graph']:
                                if node.get('@type') == 'ItemList':
                                   items = node.get('itemListElement', [])
                                   break
                        elif data.get('@type') == 'ItemList':
                            items = data.get('itemListElement', [])
                            
                        for item in items:
                            name = item.get('name')
                            if name:
                                name = name.encode('utf-8').decode('utf-8') 
                                cleaned.append(name)
                    except Exception as e:
                        print(f"JSON parsing error on page {page_num}: {e}")
            
            if cleaned:
                return cleaned

            # Fallback Method 2: Regex
            print(f"Fallback to Regex for page {page_num}")
            matches = re.findall(r'<h2[^>]*class="[^"]*font-barlow fs-2xl fw-medium text-pretty-blue mb-0[^"]*"[^>]*>(.*?)</h2>', content, re.IGNORECASE | re.DOTALL)
            
            cleaned = []
            for m in matches:
                clean_name = re.sub(r'<[^>]+>', '', m).strip()
                if clean_name:
                    cleaned.append(clean_name)
                    
            return cleaned
    except Exception as e:
        print(f"Error fetching page {page_num}: {e}")
        return []

def main():
    all_companies = []
    # Crypto list is likely smaller, try 10 pages first
    for i in range(1, 15): 
        companies = fetch_page(i)
        if not companies:
            print(f"No companies found on page {i}, stopping...")
            break
        all_companies.extend(companies)
        print(f"Found {len(companies)} companies on page {i}. Total: {len(all_companies)}")
        time.sleep(random.uniform(1.0, 3.0))
        
    unique = sorted(list(set(all_companies)))
    print(f"Total unique crypto companies scraped: {len(unique)}")
    
    with open('crypto_companies.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Company Name', 'Source'])
        for c in unique:
            writer.writerow([c, 'Built In NYC Crypto Scrape'])
            
if __name__ == "__main__":
    main()
