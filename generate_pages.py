#!/usr/bin/env python3
import json
import os
from pathlib import Path

def load_json(filepath):
    """Load JSON data from file"""
    with open(filepath, 'r') as f:
        return json.load(f)

def create_collection_pages():
    """Create content pages for each collection"""
    collections = load_json('data/collections.json')
    videos_data = load_json('data/videos.json')

    # Create collections directory
    collections_dir = Path('content/collections')
    collections_dir.mkdir(parents=True, exist_ok=True)

    for collection in collections:
        collection_id = collection['guid']
        collection_name = collection['name']

        # Create collection directory
        collection_path = collections_dir / collection_id
        collection_path.mkdir(exist_ok=True)

        # Get videos for this collection
        collection_videos = videos_data.get(collection_id, {}).get('videos', [])

        # Create _index.md for the collection
        content = f"""---
title: "{collection_name}"
collection_id: "{collection_id}"
video_count: {collection['videoCount']}
total_size: {collection['totalSize']}
type: "collection"
---
"""

        with open(collection_path / '_index.md', 'w') as f:
            f.write(content)

        print(f"Created collection page for: {collection_name}")

        # Create individual video pages
        create_video_pages(collection_id, collection_name, collection_videos)

def create_video_pages(collection_id, collection_name, videos):
    """Create content pages for videos in a collection"""

    for video in videos:
        video_id = video['guid']
        video_title = video['title']

        # Create video directory
        video_path = Path('content/collections') / collection_id / video_id
        video_path.mkdir(parents=True, exist_ok=True)

        # Format duration
        duration_seconds = video.get('length', 0)
        duration_minutes = duration_seconds // 60
        duration_hours = duration_minutes // 60
        duration_mins_remaining = duration_minutes % 60

        if duration_hours > 0:
            duration_str = f"{duration_hours}h {duration_mins_remaining}m"
        else:
            duration_str = f"{duration_minutes}m"

        # Create index.md for the video
        content = f"""---
title: "{video_title}"
video_id: "{video_id}"
collection_id: "{collection_id}"
collection_name: "{collection_name}"
duration: {duration_seconds}
duration_formatted: "{duration_str}"
width: {video.get('width', 0)}
height: {video.get('height', 0)}
views: {video.get('views', 0)}
date: "{video.get('dateUploaded', '')}"
type: "video"
---
"""

        with open(video_path / 'index.md', 'w') as f:
            f.write(content)

    print(f"  Created {len(videos)} video pages for {collection_name}")

if __name__ == '__main__':
    print("Generating Hugo pages from Bunny data...")
    create_collection_pages()
    print("\nPage generation complete!")
