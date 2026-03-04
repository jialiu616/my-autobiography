#!/bin/bash

# deploy.sh - Automated deployment script for GitHub Pages
# This script automates the deployment process to GitHub Pages

echo "🚀 Starting deployment process..."

# Check if we're in a git repository
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    echo "❌ Not a git repository. Initializing..."
    git init
    git checkout -b main
fi

# Add all files
echo "📦 Staging files..."
git add .

# Check if there are changes to commit
if ! git diff --cached --quiet; then
    # Commit changes
    echo "📝 Committing changes..."
    git commit -m "Deploy updated autobiography generator
    
    - Removed gender selection field
    - Implemented human-friendly plain text formatting
    - Removed markdown elements (##, **)
    - Enhanced content generation without direct copying
    - Improved natural storytelling flow
    
    🤖 Generated with Qoder"
    
    echo "📤 Pushing to GitHub..."
    # Push to remote (assuming origin is already set)
    git push origin main
    
    echo "✅ Deployment completed successfully!"
    echo "🌐 Visit your site at: https://[your-username].github.io/[repository-name]"
else
    echo "ℹ️  No changes to deploy"
fi