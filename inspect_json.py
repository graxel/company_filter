import urllib.request
import re
import json

URL = "https://www.builtinnyc.com/companies?page=1"

def check_structure():
    req = urllib.request.Request(
        URL, 
        headers={'User-Agent': 'Mozilla/5.0'}
    )
    with urllib.request.urlopen(req) as res:
        content = res.read().decode('utf-8')
        
    runs = re.findall(r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL)
    for r in runs:
        if 'itemListElement' in r:
            data = json.loads(r)
            items = []
            if '@graph' in data:
                for node in data['@graph']:
                    if node.get('@type') == 'ItemList':
                        items = node['itemListElement']
                        break
            elif data.get('@type') == 'ItemList':
                items = data['itemListElement']
            
            if items:
                print("Found Items:", len(items))
                print("First Item Keys:", items[0].keys())
                print("First Item:", json.dumps(items[0], indent=2))
                return

if __name__ == "__main__":
    check_structure()
