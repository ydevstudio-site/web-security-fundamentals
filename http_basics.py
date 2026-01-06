import requests

url = input("URL: ")
r = requests.get(url)

print("Status code:", r.status_code)
print("Response length:", len(r.text))
