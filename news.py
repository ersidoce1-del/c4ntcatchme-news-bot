
import feedparser
import random
import time
from datetime import datetime, timezone

FEEDS = [
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://cointelegraph.com/rss",
    "https://decrypt.co/feed",
    "https://bitcoinmagazine.com/.rss/full/"
]

POSTED = set()

def get_news():
    news = []

    for url in FEEDS:
        try:
            feed = feedparser.parse(url)

            for entry in feed.entries[:10]:
                title = entry.get("title", "").strip()
                link = entry.get("link", "").strip()
                summary = entry.get("summary", "").strip()

                if title and link and link not in POSTED:
                    news.append({
                        "title": title,
                        "link": link,
                        "summary": summary
                    })
        except Exception as error:
            print("Feed error:", error)

    return news

def create_post(article):
    title = article["title"]
    link = article["link"]

    post = (
        f"🚨 CRYPTO NEWS\n\n"
        f"{title}\n\n"
        f"Read more: {link}\n\n"
        f"#Crypto #Bitcoin #Blockchain"
    )

    return post[:275]

def main():
    print("C4NTCATCHME CRYPTO NEWS BOT")
    print("News scanner started!")

    while True:
        articles = get_news()

        for article in articles[:3]:
            print("\nNEW NEWS FOUND!")
            print(create_post(article))
            POSTED.add(article["link"])

        print("\nNext scan in 15 minutes.")
        time.sleep(900)

if __name__ == "__main__":
    main()
