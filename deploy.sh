#!/bin/bash

# VHS Static Site Deployment Script
# Builds Hugo site and deploys to remote server

set -e # Exit on error

echo "🚀 Starting deployment..."

# Build the Hugo site
echo "📦 Building Hugo site..."
hugo --minify

# Check if build was successful
if [ ! -d "public" ]; then
	echo "❌ Error: public directory not found. Build may have failed."
	exit 1
fi

echo "✅ Build completed successfully"

# Deploy to remote server using rsync
echo "📤 Deploying to sweetums..."
rsync -avz --delete \
	--exclude='.git' \
	--exclude='.DS_Store' \
	public/ \
	joren.gent:~/vhs/public_html/

echo "✅ Deployment completed successfully!"
echo "🌐 Site deployed to joren@sweetums:~/vhs/public_html"
