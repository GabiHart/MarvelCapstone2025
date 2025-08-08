import feedparser

def get_live_nasa_rss():
    url = "https://www.nasa.gov/rss/dyn/breaking_news.rss"
    feed = feedparser.parse(url)
    if feed.entries:
        return [entry.title for entry in feed.entries]
    return []

import feedparser

def get_live_planetary_rss():
    url = "https://www.planetary.org/blogs/rss.xml"
    feed = feedparser.parse(url)
    if feed.entries:
        return [entry.title for entry in feed.entries]
    return []



