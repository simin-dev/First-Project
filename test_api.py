import requests

url = "https://www.tgju.org/?act=sanarateservice&client=tgju&noview&type=json"
response = requests.get(url)
data = response.json()

print(data)  # کل JSON را چاپ می‌کنیم
