import feedparser

def fetch_latest_news(keyword):
    feed_url = f"https://news.google.com/rss/search?q={keyword}+when:1d&hl=en-IN&gl=IN&ceid=IN:en"
    feed = feedparser.parse(feed_url)
    return feed.entries[0] if feed.entries else None
