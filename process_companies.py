import csv
import pandas as pd

def main():
    # 1. Load external_companies.csv
    try:
        df = pd.read_csv('external_companies.csv')
        print(f"Loaded {len(df)} rows from external_companies.csv")
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return

    
    # Initialize final_rows early
    final_rows = []
    
    # 2. Filter for NY
    # We look for State == 'NY' or City in NYC list
    nyc_cities = ['New York', 'Brooklyn', 'Queens', 'Bronx', 'Staten Island', 'Long Island City', 'Manhattan']
    
    # Normalize
    df['State'] = df['State'].fillna('').str.upper()
    df['City'] = df['City'].fillna('').str.title()
    
    ny_companies = df[
        (df['State'] == 'NY') | 
        (df['City'].isin(nyc_cities))
    ].copy()
    
    print(f"Found {len(ny_companies)} companies in NY/NYC from external_companies.csv")
    
    # 2b. Load yc_companies.csv
    try:
        yc_df = pd.read_csv('yc_companies.csv')
        print(f"Loaded {len(yc_df)} rows from yc_companies.csv")
        # Filter for NY
        # Columns: "Company Name","City","State"
        # Normalize columns
        yc_df['State'] = yc_df['State'].fillna('').str.upper()
        yc_df['City'] = yc_df['City'].fillna('').str.title()
        
        yc_ny = yc_df[
            (yc_df['State'] == 'NY') | 
            (yc_df['City'].isin(nyc_cities))
        ].copy()
        
        print(f"Found {len(yc_ny)} companies in NY/NYC from yc_companies.csv")
        
        for _, row in yc_ny.iterrows():
            final_rows.append({
                "Company Name": row['Company Name'],
                "Industry": row.get('Company Description', 'Unknown')[:50] + "...",
                "Location": row['City'],
                "Notes": "Y Combinator - " + str(row.get('Website', ''))
            })
    except Exception as e:
        print(f"Error loading YC CSV: {e}")
        
    # 2c. Load builtin_companies.csv
    try:
        bi_df = pd.read_csv('builtin_companies.csv')
        print(f"Loaded {len(bi_df)} rows from builtin_companies.csv")
        # Columns: "Company Name", "Source"
        for _, row in bi_df.iterrows():
            final_rows.append({
                "Company Name": row['Company Name'],
                "Industry": "Tech/Startups (Built In NYC)",
                "Location": "NYC",
                "Notes": "Built In NYC Scrape"
            })
    except Exception as e:
         print(f"Error loading Built In CSV: {e}")

    
    # 3. Add High Priority list
    high_priority = [
        {"Company Name": "Citadel Securities", "Industry": "Finance", "Location": "FiDi", "Notes": "High Priority - Data Science"},
        {"Company Name": "JPMorgan Chase", "Industry": "Finance", "Location": "FiDi", "Notes": "High Priority - Data Science"},
        {"Company Name": "Capital One", "Industry": "Finance", "Location": "FiDi", "Notes": "High Priority - Data Science"},
        {"Company Name": "Bank of America", "Industry": "Finance", "Location": "FiDi", "Notes": "High Priority - Data Science"},
        {"Company Name": "Two Sigma", "Industry": "Finance", "Location": "Tribeca/FiDi", "Notes": "High Priority - Data Science"},
        {"Company Name": "Alphadyne Asset Management", "Industry": "Finance", "Location": "FiDi", "Notes": "Hedge Fund"},
        {"Company Name": "Foresight Ventures", "Industry": "VC/Crypto", "Location": "WTC", "Notes": "Crypto/Web3"},
        {"Company Name": "Landis", "Industry": "Fintech", "Location": "FiDi", "Notes": "Fintech Startup"},
        {"Company Name": "Betterment", "Industry": "Fintech", "Location": "NYC", "Notes": "Fintech"},
        {"Company Name": "Capitolis", "Industry": "Fintech", "Location": "NYC", "Notes": "Fintech"},
        {"Company Name": "iCapital Network", "Industry": "Fintech", "Location": "NYC", "Notes": "Fintech"},
        {"Company Name": "Paxos", "Industry": "Fintech", "Location": "NYC", "Notes": "Blockchain"},
        {"Company Name": "MarketFactory", "Industry": "Fintech", "Location": "NYC", "Notes": "Fintech"},
        {"Company Name": "Quovo", "Industry": "Fintech", "Location": "NYC", "Notes": "Fintech"},
        {"Company Name": "Novus", "Industry": "Finance", "Location": "NYC", "Notes": "Analytics"},
        {"Company Name": "SeedInvest", "Industry": "Fintech", "Location": "NYC", "Notes": "Crowdfunding"},
        {"Company Name": "Petal", "Industry": "Fintech", "Location": "NYC", "Notes": "Credit"},
        {"Company Name": "Stash", "Industry": "Fintech", "Location": "NYC", "Notes": "Investing"},
        {"Company Name": "Jeeves", "Industry": "Fintech", "Location": "NYC", "Notes": "Expense Mgmt"},
        {"Company Name": "Alloy", "Industry": "Fintech", "Location": "FiDi", "Notes": "Identity"},
        {"Company Name": "Lemonade", "Industry": "Insurtech", "Location": "FiDi", "Notes": "Insurance"},
        {"Company Name": "Melio", "Industry": "Fintech", "Location": "FiDi", "Notes": "Payments"},
        {"Company Name": "Canoe", "Industry": "Fintech", "Location": "FiDi", "Notes": "AI/Investments"},
        {"Company Name": "VettaFi", "Industry": "Fintech", "Location": "FiDi", "Notes": "Data/Analytics"},
        {"Company Name": "Yieldstreet", "Industry": "Fintech", "Location": "FiDi", "Notes": "Alternative Investments"},
        {"Company Name": "Cockroach Labs", "Industry": "Tech", "Location": "SoHo", "Notes": "Database"},
        {"Company Name": "TripleLift", "Industry": "Tech", "Location": "SoHo", "Notes": "AdTech"},
        {"Company Name": "Vestwell", "Industry": "Fintech", "Location": "SoHo", "Notes": "Retirement"},
        {"Company Name": "Hudson River Trading", "Industry": "Finance", "Location": "FiDi", "Notes": "HFT"},
        {"Company Name": "Jane Street", "Industry": "Finance", "Location": "FiDi", "Notes": "HFT"},
        {"Company Name": "Moody's", "Industry": "Finance", "Location": "WTC", "Notes": "Analytics"},
        {"Company Name": "MSCI", "Industry": "Finance", "Location": "WTC", "Notes": "Analytics"},
        {"Company Name": "S&P Global", "Industry": "Finance", "Location": "FiDi", "Notes": "Analytics"},
        {"Company Name": "Spotify", "Industry": "Tech", "Location": "WTC", "Notes": "Tech"},
        {"Company Name": "Uber", "Industry": "Tech", "Location": "WTC", "Notes": "Tech"},
        
        # Add found companies from search
        {"Company Name": "Garner Health", "Industry": "Healthtech", "Location": "NYC", "Notes": "Data Science"},
        {"Company Name": "SG Analytics", "Industry": "Analytics", "Location": "NYC", "Notes": "Data Science"},
        {"Company Name": "Persistent Systems", "Industry": "Tech", "Location": "NYC", "Notes": "Data Science"},
        {"Company Name": "CHEQ", "Industry": "Security", "Location": "NYC", "Notes": "Data Science"},
        {"Company Name": "Monte Carlo", "Industry": "Data", "Location": "NYC", "Notes": "Data Observability"},
        {"Company Name": "MetLife", "Industry": "Insurance", "Location": "NYC", "Notes": "Big Data"},
        {"Company Name": "New York Life", "Industry": "Insurance", "Location": "NYC", "Notes": "Big Data"},
        {"Company Name": "PagerDuty", "Industry": "Tech", "Location": "NYC", "Notes": "Tech"},
        {"Company Name": "Particle Health", "Industry": "Healthtech", "Location": "NYC", "Notes": "Data"},
        {"Company Name": "Hex", "Industry": "Data", "Location": "NYC", "Notes": "Data Platform"},
        {"Company Name": "Genius Sports", "Industry": "Sports Tech", "Location": "NYC", "Notes": "AI"},
        {"Company Name": "Datadog", "Industry": "Tech", "Location": "NYC", "Notes": "Observability"},
        {"Company Name": "monday.com", "Industry": "Tech", "Location": "NYC", "Notes": "Productivity"},
        {"Company Name": "Flatiron Health", "Industry": "Healthtech", "Location": "NYC", "Notes": "Oncology Data"},
        {"Company Name": "dYdX", "Industry": "Crypto", "Location": "NYC", "Notes": "DeFi"},
        {"Company Name": "Clair", "Industry": "Fintech", "Location": "NYC", "Notes": "Banking"},
        {"Company Name": "D. E. Shaw", "Industry": "Finance", "Location": "NYC", "Notes": "Hedge Fund"},
        {"Company Name": "Millennium Management", "Industry": "Finance", "Location": "NYC", "Notes": "Hedge Fund"},
        {"Company Name": "Citadel", "Industry": "Finance", "Location": "NYC", "Notes": "Hedge Fund"},
        {"Company Name": "Point72", "Industry": "Finance", "Location": "NYC", "Notes": "Hedge Fund"},
        {"Company Name": "Renaissance Technologies", "Industry": "Finance", "Location": "Long Island/NYC", "Notes": "Quant Fund"},
        {"Company Name": "AQR Capital Management", "Industry": "Finance", "Location": "NYC", "Notes": "Quant Fund"},
        {"Company Name": "Voleon Securities", "Industry": "Finance", "Location": "NYC", "Notes": "Hedge Fund"},
    ]

    # 3b. Add Crypto List (Manual + Scraped)
    # Manual high priority crypto
    crypto_manual = [
        {"Company Name": "Uniswap Labs", "Industry": "Crypto/DeFi", "Location": "SoHo", "Notes": "DEX Protocol"},
        {"Company Name": "OpenSea", "Industry": "Crypto/NFT", "Location": "SoHo", "Notes": "NFT Marketplace"},
        {"Company Name": "Gemini", "Industry": "Crypto", "Location": "NYC", "Notes": "Exchange"},
        {"Company Name": "Coinbase", "Industry": "Crypto", "Location": "Hudson Yards", "Notes": "Exchange"},
        {"Company Name": "Chainalysis", "Industry": "Crypto/Security", "Location": "NYC", "Notes": "Blockchain Data"},
        {"Company Name": "Paxols", "Industry": "Crypto", "Location": "NYC", "Notes": "Stablecoin/Infra"},
        {"Company Name": "Ava Labs", "Industry": "Crypto", "Location": "NYC", "Notes": "Avalanche Blockchain"},
        {"Company Name": "Consensys", "Industry": "Crypto", "Location": "NYC", "Notes": "Ethereum Infra"},
        {"Company Name": "Fireblocks", "Industry": "Crypto", "Location": "NYC", "Notes": "Security"},
        {"Company Name": "NYDIG", "Industry": "Crypto", "Location": "NYC", "Notes": "Bitcoin Finance"},
    ]
    
    for item in crypto_manual:
        high_priority.append(item)
        
    # Load Scraped Crypto
    try:
        cr_df = pd.read_csv('crypto_companies.csv')
        print(f"Loaded {len(cr_df)} rows from crypto_companies.csv")
        for _, row in cr_df.iterrows():
            final_rows.append({
                "Company Name": row['Company Name'],
                "Industry": "Crypto/Blockchain",
                "Location": "NYC",
                "Notes": "Built In NYC Crypto"
            })
    except Exception as e:
        print(f"Error loading Crypto CSV: {e}")

    # 3c. Add Robotics List (Manual + Scraped)
    robotics_manual = [
        {"Company Name": "Opentrons Labworks", "Industry": "Robotics/Biotech", "Location": "Long Island City", "Notes": "Lab Automation"},
        {"Company Name": "Skyline Robotics", "Industry": "Robotics", "Location": "NYC", "Notes": "Industrial Cleaning"},
        {"Company Name": "Toggle Robotics", "Industry": "Robotics/Construction", "Location": "NYC", "Notes": "Construction Tech"},
        {"Company Name": "Promobot", "Industry": "Robotics", "Location": "NYC", "Notes": "Service Robots"},
        {"Company Name": "SharkNinja", "Industry": "Consumer Robotics", "Location": "NYC", "Notes": "Appliances/Robotics"},
        {"Company Name": "Temi", "Industry": "Robotics", "Location": "NYC", "Notes": "Personal Robots"},
    ]
    
    for item in robotics_manual:
        high_priority.append(item)
        
    try:
        rb_df = pd.read_csv('robotics_companies.csv')
        print(f"Loaded {len(rb_df)} rows from robotics_companies.csv")
        for _, row in rb_df.iterrows():
            final_rows.append({
                "Company Name": row['Company Name'],
                "Industry": "Robotics/Hardware",
                "Location": "NYC",
                "Notes": "Built In NYC Robotics"
            })
    except Exception as e:
        print(f"Error loading Robotics CSV: {e}")

    # 3d. Add FiDi Finance Giants (Manual)
    fidi_manual = [
        {"Company Name": "Goldman Sachs", "Industry": "Finance", "Location": "FiDi/West St", "Notes": "Investment Banking"},
        {"Company Name": "American Express", "Industry": "Finance", "Location": "FiDi/Brookfield", "Notes": "Payments/Credit"},
        {"Company Name": "BNY Mellon", "Industry": "Finance", "Location": "FiDi/Brookfield", "Notes": "Banking"},
        {"Company Name": "Virtu Financial", "Industry": "Finance", "Location": "FiDi", "Notes": "HFT/Market Maker"},
        {"Company Name": "Tower Research Capital", "Industry": "Finance", "Location": "FiDi", "Notes": "HFT"},
        {"Company Name": "Capstone Investment Advisors", "Industry": "Finance", "Location": "WTC", "Notes": "Hedge Fund"},
        {"Company Name": "IEX Group", "Industry": "Finance/Tech", "Location": "WTC", "Notes": "Exchange/Tech"},
        {"Company Name": "Oppenheimer & Co.", "Industry": "Finance", "Location": "FiDi", "Notes": "Investment Bank"},
        {"Company Name": "Brown Brothers Harriman", "Industry": "Finance", "Location": "FiDi", "Notes": "Banking"},
        {"Company Name": "DailyPay", "Industry": "Fintech", "Location": "FiDi", "Notes": "Fintech"},
        {"Company Name": "MoneyLion", "Industry": "Fintech", "Location": "FiDi", "Notes": "Fintech"},
        {"Company Name": "Wilshire Phoenix", "Industry": "Finance", "Location": "FiDi", "Notes": "Asset Management"},
    ]
    
    for item in fidi_manual:
        high_priority.append(item)
    
    # 4. Standardize and Merge
    # final_rows already has data from Built In
    
    # From CSV
    for _, row in ny_companies.iterrows():
        final_rows.append({
            "Company Name": row['Company Name'],
            "Industry": row.get('Company Description', 'Unknown')[:50] + "...", # truncate description
            "Location": row['City'],
            "Notes": row.get('Website', '')
        })
        
    # From High Priority
    for item in high_priority:
        final_rows.append(item)
        
    # 5. Deduplicate by Name
    unique_companies = {}
    for r in final_rows:
        name = r['Company Name'].strip()
        if name not in unique_companies:
            unique_companies[name] = r
    
    print(f"Total unique companies: {len(unique_companies)}")
    
    # 6. Write to companies.csv
    keys = ["Company Name", "Industry", "Location", "Notes"]
    with open('companies.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(unique_companies.values())
        
    print("Written to companies.csv")

if __name__ == "__main__":
    main()
