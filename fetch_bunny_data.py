#!/usr/bin/env python3
import os
import json
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BUNNY_API_KEY = os.getenv('BUNNY_API_KEY')
BUNNY_LIBRARY_ID = os.getenv('BUNNY_LIBRARY_ID')
BUNNY_CDN_HOSTNAME = os.getenv('BUNNY_CDN_HOSTNAME')

# API endpoints
BASE_URL = 'https://video.bunnycdn.com'
COLLECTIONS_URL = f'{BASE_URL}/library/{BUNNY_LIBRARY_ID}/collections'
VIDEOS_URL = f'{BASE_URL}/library/{BUNNY_LIBRARY_ID}/videos'

# Headers for API requests
headers = {
    'AccessKey': BUNNY_API_KEY,
    'accept': 'application/json'
}

def fetch_collections():
    """Fetch all collections from Bunny API"""
    print("Fetching collections...")
    try:
        response = requests.get(COLLECTIONS_URL, headers=headers)
        response.raise_for_status()
        collections = response.json()
        print(f"Found {len(collections['items']) if 'items' in collections else len(collections)} collections")
        return collections
    except Exception as e:
        print(f"Error fetching collections: {e}")
        return None

def fetch_videos(collection_id=None):
    """Fetch all videos, optionally filtered by collection"""
    print(f"Fetching videos{' for collection ' + collection_id if collection_id else ''}...")
    try:
        url = VIDEOS_URL
        if collection_id:
            url += f'?collection={collection_id}'

        response = requests.get(url, headers=headers)
        response.raise_for_status()
        videos = response.json()
        count = len(videos['items']) if 'items' in videos else len(videos)
        print(f"Found {count} videos")
        return videos
    except Exception as e:
        print(f"Error fetching videos: {e}")
        return None

def save_data():
    """Fetch and save all data to Hugo data directory"""
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)

    # Fetch and save collections
    collections = fetch_collections()
    if collections:
        # Handle both list and paginated response formats
        collections_data = collections.get('items', collections) if isinstance(collections, dict) else collections

        with open(data_dir / 'collections.json', 'w') as f:
            json.dump(collections_data, f, indent=2)
        print(f"Saved collections to data/collections.json")

        # Fetch and save videos for each collection
        videos_by_collection = {}
        for collection in collections_data:
            collection_id = collection.get('guid') or collection.get('id')
            collection_name = collection.get('name', 'Unknown')

            if collection_id:
                videos = fetch_videos(collection_id)
                if videos:
                    videos_data = videos.get('items', videos) if isinstance(videos, dict) else videos
                    videos_by_collection[collection_id] = {
                        'collection': collection,
                        'videos': videos_data
                    }

        # Save all videos grouped by collection
        with open(data_dir / 'videos.json', 'w') as f:
            json.dump(videos_by_collection, f, indent=2)
        print(f"Saved videos to data/videos.json")

    # Also fetch all videos (not filtered by collection)
    all_videos = fetch_videos()
    if all_videos:
        videos_data = all_videos.get('items', all_videos) if isinstance(all_videos, dict) else all_videos
        with open(data_dir / 'all_videos.json', 'w') as f:
            json.dump(videos_data, f, indent=2)
        print(f"Saved all videos to data/all_videos.json")

    # Save CDN hostname and library ID for use in templates
    config = {
        'cdn_hostname': BUNNY_CDN_HOSTNAME,
        'library_id': BUNNY_LIBRARY_ID
    }
    with open(data_dir / 'config.json', 'w') as f:
        json.dump(config, f, indent=2)
    print(f"Saved config to data/config.json")

if __name__ == '__main__':
    save_data()
    print("\nData fetching complete!")
