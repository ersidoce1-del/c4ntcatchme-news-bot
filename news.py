
import feedparser
import re
from html import unescape

FEEDS = [
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://cointelegraph.com/rss",
    "https://decrypt.co/feed",
    "https://bitcoinmagazine.com/.rss/full/"
]

def clean_text(text):
    text = re.sub(r"<[^>]+>", " ", text)
    return unescape(text).strip()

def get_news():
    articles = []
    seen = set()

    for url in FEEDS:
        try:
            feed = feedparser.parse(url)

            for entry in feed.entries[:10]:
                title = clean_text(entry.get("title", ""))
                link = entry.get("link", "")

                if title and link and link not in seen:
                    seen.add(link)
                    articles.append({
                        "title": title,
                        "link": link
                    })

        except Exception as error:
            print("Feed error:", error)

    return articles

def main():
    print("C4NTCATCHME CRYPTO NEWS BOT")
    print("Scanning crypto news...")

    articles = get_news()

    if not articles:
        print("No news found.")
        return

    for article in articles[:3]:
        post = (
            "🚨 CRYPTO NEWS\n\n"
            + article["title"]
            + "\n\nRead more: "
            + article["link"]
            + "\n\n#Crypto #Bitcoin #Blockchain"
        )

        print("\nNEW NEWS FOUND!")
        print(post[:275])
        print("=" * 40)

    print("News scan completed!")

if __name__ == "__main__":
    main()
