import requests

url = 'https://www.kfc.com'
resp = requests.get(url, timeout=20)
print('status', resp.status_code)
text = resp.text
print('length', len(text))
for term in ['search', 'Search', 'input', 'menu', 'order', 'popup', 'navigation']:
    print(term, term in text)
print(text[:4000])
