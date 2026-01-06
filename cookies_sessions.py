import requests

url = input("URL: ")
r = requests.get(url)

print("Cookies:")
for c in r.cookies:
    print(c.name, "=", c.value)
