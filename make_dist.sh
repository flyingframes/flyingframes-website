#!/bin/sh
# Builds the site and prepares the deploy copy in ./dist (what goes live on flyingframes.in).
set -e
cd "$(dirname "$0")"
python3 src/build.py
rm -rf dist && mkdir dist
cp -r assets index.html services.html content.html sponsor.html about.html privacy.html 404.html \
  construction-progress-updates.html promotional-videos.html property-tours.html land-and-plot-videos.html \
  stock-aerial-footage.html sitemap.xml robots.txt .htaccess dist/
sed -i '/<meta name="claude:search"/d' dist/*.html
# YouTube Data API key, restricted to flyingframes.in in Google Cloud
sed -i "s|window.FF_YT_KEY = '';|window.FF_YT_KEY = 'AIzaSyDyNHyQyz3AsQ8FMThDeL8lgNMOihDwRaY';|" dist/assets/site.js
echo "dist ready"
