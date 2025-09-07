import os
from googleapiclient.discovery import build

API_KEY = "AIzaSyB8nXppvUnk5a2wOq9IejorfLgHpD8KHyM"
YOUTUBE_API_SERVICE_NAME = "youtube"
YOUTUBE_API_VERSION = "v3"

# Mapping category names to YouTube IDs
CATEGORIES = {
    "film_animation": 1,
    "entertainment": 24,
    "education": 27
}

def get_trending_videos(niche):
    youtube = build(YOUTUBE_API_SERVICE_NAME, YOUTUBE_API_VERSION, developerKey=API_KEY)

    category_id = CATEGORIES.get(niche.lower())
    if not category_id:
        print(f"Niche '{niche}' not found. Available: {list(CATEGORIES.keys())}")
        return

    request = youtube.videos().list(
        part="snippet",
        chart="mostPopular",
        regionCode="US",
        videoCategoryId=category_id,
        maxResults=10
    )
    response = request.execute()

    print(f"\nTrending videos for niche: {niche.title()}")
    print("=" * 50)
    for video in response["items"]:
        title = video["snippet"]["title"]
        tags = video["snippet"].get("tags", [])
        print(f"Title: {title}")
        print(f"Tags: {tags}")
        print("-" * 40)

if __name__ == "__main__":
    # Fetch bedtime story related categories
    get_trending_videos("film_animation")
    get_trending_videos("entertainment")
    get_trending_videos("education")
