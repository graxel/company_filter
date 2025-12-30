import urllib.request
import re
import csv
import time
import random
import json

BASE_URL = "https://www.builtinnyc.com/companies?page={}"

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
            
            # Simple regex to find company names in the list
            # They usually appear in <h2> or similar tags with specific classes
            # e.g. <h2 class="h5">Company Name</h2> or <div class="company-title">
            # Let's try a broad capture first or look for the structure
            
            # BuiltIn structure logic:
            # Often <div class="company-card"> ... <h2 class="company-title">Name</h2>
            # Note: The classes change. Let's look for "title": "Company Name" or similar metadata if scraping raw HTML
            
            # Method 1: JSON-LD extraction (High quality)
            # Look for <script type="application/ld+json"> containing "itemListElement"
            json_ld_matches = re.findall(r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL)
            cleaned = []
            
            for script_content in json_ld_matches:
                if 'itemListElement' in script_content and 'Top Tech Companies' in script_content:
                    try:
                        data = json.loads(script_content)
                        # data could be a list or dict. The example showed a dict with @graph or direct.
                        # The example showed {"@context":..., "@graph": [...]}
                        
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
                                # Clean unicode
                                name = name.encode('utf-8').decode('utf-8') 
                                cleaned.append(name)
                    except Exception as e:
                        print(f"JSON parsing error on page {page_num}: {e}")
            
            if cleaned:
                return cleaned

            # Fallback Method 2: Regex for H2
            print(f"Fallback to Regex for page {page_num}")
            matches = re.findall(r'<h2[^>]*class="[^"]*font-barlow fs-2xl fw-medium text-pretty-blue mb-0[^"]*"[^>]*>(.*?)</h2>', content, re.IGNORECASE | re.DOTALL)
            
            cleaned = []
            for m in matches:
                # Remove tags if any
                clean_name = re.sub(r'<[^>]+>', '', m).strip()
                if clean_name:
                    cleaned.append(clean_name)
                    
            return cleaned
    except Exception as e:
        print(f"Error fetching page {page_num}: {e}")
        return []

def main():
    all_companies = []
    for i in range(1, 40): # Fetch first 40 pages (~2000 potential results if 50/page)
        companies = fetch_page(i)
        if not companies:
            print(f"No companies found on page {i}, stopping or retrying...")
            # If we miss one page, maybe just continue, but if 0 it might be blocked or end
            if i > 1 and not companies:
                 print("Stopping.")
                 break
        all_companies.extend(companies)
        print(f"Found {len(companies)} companies on page {i}. Total: {len(all_companies)}")
        time.sleep(random.uniform(1.0, 3.0)) # Polite delay
        
    # Deduplicate
    unique = sorted(list(set(all_companies)))
    print(f"Total unique companies scraped: {len(unique)}")
    
    with open('builtin_companies.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Company Name', 'Source'])
        for c in unique:
            writer.writerow([c, 'Built In NYC Scrape'])
            
if __name__ == "__main__":
    main()
