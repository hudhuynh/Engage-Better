import requests, json, time

url = 'https://gatech.campuslabs.com/engage/api/discovery/search/organizations'
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Referer': 'https://gatech.campuslabs.com/engage/organizations',
    'Accept': 'application/json',
}

all_clubs = []
skip = 0
top = 100

while True:
    params = {
        'orderBy[0]': 'UpperName asc',
        'top': top,
        'filter': '',
        'query': '',
        'skip': skip
    }
    r = requests.get(url, headers=headers, params=params)
    data = r.json()
    clubs = data.get('value', [])
    if not clubs:
        break
    for club in clubs:
        all_clubs.append({
            'name': club.get('Name', ''),
            'shortName': club.get('ShortName', ''),
            'description': club.get('Description', ''),
            'summary': club.get('Summary', ''),
            'categories': club.get('CategoryNames', []),
            'websiteKey': club.get('WebsiteKey', ''),
            'status': club.get('Status', ''),
        })
    print(f"Fetched {len(all_clubs)} clubs so far...")
    skip += top
    if skip >= data.get('@odata.count', 0):
        break
    time.sleep(0.3)

with open('/Users/hudsonhuynh/engage_better/src/clubs.json', 'w') as f:
    json.dump(all_clubs, f, indent=2)

print(f"Done! Saved {len(all_clubs)} clubs to clubs.json")