import requests

res = requests.get('https://automatetheboringstuff.com/files/rj.txt')

res.status_code

print(res.text[:500])
