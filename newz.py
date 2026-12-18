import requests

query=input("what type of news are you interested in today ?")
api="pub_9b16f310f96d4343af1d8c6af9a06d95"

url=f"https://newsdata.io/api/2/news?apikey={api}&q={query}&source_priority=top"

print(url)
r = requests.get(url)
data=r.json()
articles=data["results"]

for index,article in enumerate(articles):
    print(index+1, article["title"], article["url"])
    print("\n----------------------------\n")