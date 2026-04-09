import requests
import time
import json
import os
from datetime import datetime

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

HEADERS = {"User-Agent": "TrendPulse/1.0"}

CATEGORY_KEYWORDS = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api"],
    "worldnews": ["war", "government", "president", "election", "climate"],
    "sports": ["sport", "game", "team", "player", "league"],
    "science": ["research", "study", "space", "physics", "biology"],
    "entertainment": ["movie", "music", "film", "show", "game"]
}

def pick_category(title: str) -> str:
    """
    Decide a category based on keywords present in the title.
    If nothing matches, return 'other'.
    """
    t = title.lower()
    for cat, words in CATEGORY_KEYWORDS.items():
        for w in words:
            if w in t:
                return cat
    return "other"

def fetch_top_ids(limit=20):
    """Get top story IDs (limit used for faster testing)."""
    try:
        resp = requests.get(TOP_STORIES_URL, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        ids = resp.json()
        print(f"Fetched {len(ids)} IDs, using first {limit}")
        return ids[:limit]
    except Exception as e:
        print("Failed to fetch top IDs:", e)
        return []

def fetch_story(story_id):
    """Fetch a single story by ID. Returns dict or None."""
    try:
        url = ITEM_URL.format(story_id)
        resp = requests.get(url, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"Error for ID {story_id}:", e)
        return None

def main():
    print("Starting data collection...")

    story_ids = fetch_top_ids(limit=50)
    results = []

    per_cat_count = {
        "technology": 0,
        "worldnews": 0,
        "sports": 0,
        "science": 0,
        "entertainment": 0
    }

    for sid in story_ids:
        print(f"Processing {sid}...")

        story = fetch_story(sid)
        if not story or "title" not in story:
            continue

        cat = pick_category(story["title"])

        if cat in per_cat_count and per_cat_count[cat] >= 25:
            continue

        post = {
            "post_id": story.get("id"),
            "title": story.get("title"),
            "subreddit": cat, 
            "score": story.get("score", 0),
            "num_comments": story.get("descendants", 0),
            "author": story.get("by"),
            "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        results.append(post)

        if cat in per_cat_count:
            per_cat_count[cat] += 1

        if sum(per_cat_count.values()) >= 125:
            break

        time.sleep(2)

    print("\nDone.")
    print(f"Collected: {len(results)}")
    print("Breakdown:", per_cat_count)

    if not os.path.exists("data"):
        os.makedirs("data")

    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=4)
        print("Saved to:", filename)
    except Exception as e:
        print("Save failed:", e)

if __name__ == "__main__":
    main()