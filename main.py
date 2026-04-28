import requests

url = "https://www.reddit.com/r/wallstreetbets/hot.json"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36",
    "Accept": "application/json,text/plain,*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.reddit.com/",
}


res = requests.get(url, headers=headers)
data = res.json()

posts = data["data"]["children"]
base_url = "https://www.reddit.com"
for post in posts:
    data = post["data"]

    title = data["title"]
    permalink = data["permalink"]

    print(title)
    print(permalink)

    comment_url = base_url + permalink + ".json"
    print(comment_url)
