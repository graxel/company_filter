import urllib.request
import re
import csv
import time
import concurrent.futures

BASE_URL = "https://downtownny.com/directory/page/{}/"

# Manual list of high-priority companies found in research
HIGH_PRIORITY = [
    ("Citadel Securities", "Finance", "FiDi", "High Priority - Data Science"),
    ("JPMorgan Chase", "Finance", "FiDi", "High Priority - Data Science"),
    ("Capital One", "Finance", "FiDi", "High Priority - Data Science"),
    ("Bank of America", "Finance", "FiDi", "High Priority - Data Science"),
    ("Two Sigma", "Finance", "Tribeca/FiDi", "High Priority - Data Science"),
    ("Alphadyne Asset Management", "Finance", "FiDi", "Hedge Fund"),
    ("Foresight Ventures", "VC/Crypto", "WTC", "Crypto/Web3"),
    ("Landis", "Fintech", "FiDi", "Fintech Startup"),
    ("Betterment", "Fintech", "NYC", "Fintech"),
    ("Capitolis", "Fintech", "NYC", "Fintech"),
    ("iCapital Network", "Fintech", "NYC", "Fintech"),
    ("Paxos", "Fintech", "NYC", "Blockchain"),
    ("MarketFactory", "Fintech", "NYC", "Fintech"),
    ("Quovo", "Fintech", "NYC", "Fintech"),
    ("Novus", "Finance", "NYC", "Analytics"),
    ("SeedInvest", "Fintech", "NYC", "Crowdfunding"),
    ("Petal", "Fintech", "NYC", "Credit"),
    ("Stash", "Fintech", "NYC", "Investing"),
    ("Jeeves", "Fintech", "NYC", "Expense Mgmt"),
    ("Alloy", "Fintech", "FiDi", "Identity"),
    ("Lemonade", "Insurtech", "FiDi", "Insurance"),
    ("Melio", "Fintech", "FiDi", "Payments"),
    ("Canoe", "Fintech", "FiDi", "AI/Investments"),
    ("VettaFi", "Fintech", "FiDi", "Data/Analytics"),
    ("Yieldstreet", "Fintech", "FiDi", "Alternative Investments"),
    ("Cockroach Labs", "Tech", "SoHo", "Database"),
    ("TripleLift", "Tech", "SoHo", "AdTech"),
    ("Vestwell", "Fintech", "SoHo", "Retirement"),
    ("Hudson River Trading", "Finance", "FiDi", "HFT"),
    ("Jane Street", "Finance", "FiDi", "HFT"),
    ("Moody's", "Finance", "WTC", "Analytics"),
    ("MSCI", "Finance", "WTC", "Analytics"),
    ("S&P Global", "Finance", "FiDi", "Analytics"),
    ("Spotify", "Tech", "WTC", "Tech"),
    ("Uber", "Tech", "WTC", "Tech"),
]

def fetch_page(page_num):
    try:
        print(f"Fetching page {page_num}...")
        req = urllib.request.Request(
            BASE_URL.format(page_num), 
            data=None, 
            headers={
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            }
        )
        try:
            with urllib.request.urlopen(req, timeout=10) as response:
                if response.getcode() != 200:
                    return []
                content = response.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print(f"Page {page_num} not found (end of list?).")
                return []
            print(f"Error page {page_num}: {e}")
            return []

        # Regex to find the name within the structure
        matches = re.findall(r'<div class="biz-dir__listing[^"]*">.*?<strong>(.*?)</strong>', content, re.DOTALL)
        cleaned = []
        for m in matches:
            m = m.replace('&amp;', '&').replace('&#038;', '&').replace('&#8217;', "'")
            cleaned.append(m.strip())
        return cleaned
    except Exception as e:
        print(f"Error page {page_num}: {e}")
        return []

def main():
    all_companies = []
    
    priority_names = {p[0] for p in HIGH_PRIORITY}
    
    # fetch/scrape pages 1 to 200
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        future_to_page = {executor.submit(fetch_page, i): i for i in range(1, 191)}
        for future in concurrent.futures.as_completed(future_to_page):
            page_companies = future.result()
            all_companies.extend(page_companies)
    
    scraped_companies = sorted(list(set(all_companies)))
    
    print(f"Found {len(scraped_companies)} unique companies from scrape.")
    
    final_list = []
    for p in HIGH_PRIORITY:
        final_list.append(list(p))
    
    for comp in scraped_companies:
        if comp not in priority_names:
            final_list.append([comp, 'Unknown', 'Downtown NYC', 'Scraped from Downtown Alliance'])
            
    with open('companies.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Company Name', 'Industry', 'Location', 'Notes'])
        writer.writerows(final_list)
        
    print(f"Total companies written: {len(final_list)}")

if __name__ == "__main__":
    main()
