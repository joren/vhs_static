# VHS Video Library

A static site built with Hugo to display digitalized family videos hosted on Bunny.net Stream.

## Features

- 🎬 Browse video collections organized by category
- 🎥 Embedded Bunny.net video player with direct streaming
- 🌐 Fully responsive design with modern light theme
- 🇳🇱 Dutch language interface
- 📱 Sticky header that transforms on scroll
- ⚡ Fast static site generation

## Prerequisites

- [Hugo Extended](https://gohugo.io/installation/) (>= 0.123.0)
- Python 3.x
- `rsync` (for deployment)
- Bunny.net Stream API credentials

## Setup

1. Clone the repository
2. Create a `.env` file with your Bunny.net credentials:

```env
BUNNY_API_KEY=your-api-key-here
BUNNY_LIBRARY_ID=your-library-id
BUNNY_CDN_HOSTNAME=your-cdn-hostname.b-cdn.net
```

3. Install Python dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install requests python-dotenv
```

## Updating Video Data

To fetch the latest videos and collections from Bunny.net:

```bash
source venv/bin/activate
python3 fetch_bunny_data.py
```

This script will:

- Fetch all collections from your Bunny video library
- Retrieve all videos for each collection
- Save data as JSON files in the `data/` directory
- Store CDN configuration for video playback

After fetching new data, generate Hugo content pages:

```bash
python3 generate_pages.py
```

This creates Hugo page bundles for each collection and video.

## Local Development

Start the Hugo development server:

```bash
hugo server --buildDrafts
```

The site will be available at <http://localhost:1313/>

Hugo will automatically rebuild when you make changes to layouts or content.

## Building the Site

To build the static site for production:

```bash
hugo --minify
```

This generates optimized HTML/CSS in the `public/` directory.

## Deployment

Deploy the site to your server with the automated deployment script:

```bash
./deploy.sh
```

This script will:

1. Build the site with Hugo (with minification)
2. Validate the build succeeded
3. Use `rsync` to upload files to `joren.gent:~/vhs/public_html/`
4. Clean up old files on the server

### Manual Deployment

If you prefer to deploy manually:

```bash
hugo --minify
rsync -avz --delete public/ user@server:~/path/to/public_html/
```

## Project Structure

```
.
├── archetypes/          # Hugo content templates
├── content/            # Generated video/collection pages
│   └── collections/    # Collection and video page bundles
├── data/               # JSON data from Bunny API
│   ├── collections.json
│   ├── videos.json
│   └── config.json
├── layouts/            # Hugo templates
│   ├── _default/       # Base templates
│   ├── collection/     # Collection list templates
│   ├── video/          # Video player templates
│   └── index.html      # Homepage template
├── static/             # Static assets
├── fetch_bunny_data.py # Bunny API data fetcher
├── generate_pages.py   # Hugo page generator
├── deploy.sh           # Deployment script
└── hugo.toml           # Hugo configuration
```

## Customization

### Filtering Collections

To hide specific collections from the homepage, edit `layouts/index.html`:

```go
{{ if ne .name "collection-name-to-hide" }}
```

### Styling

The site uses a modern light theme with purple accents. Main colors:

- Background gradient: `#f0f9ff` to `#e0e7ff`
- Primary purple: `#7c3aed`
- Dark purple: `#5b21b6`
- Light purple: `#a78bfa`

Styles are inline in the layout files under `{{ define "styles" }}` blocks.

## License

Private family video collection.
