import requests

url = 'https://www.groupon.com/local/san-diego'
resp = requests.get(url, timeout=20)
print(resp.status_code)
print(resp.text[:4000])
