import requests

url = input("URL: ")
r = requests.get(url)

important_headers = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "Strict-Transport-Security"
]

for h in important_headers:
    print(f"{h}:", r.headers.get(h, "Not set"))
