#!/bin/sh
# Builds the site and prepares the deploy copy in ./dist (what goes live on flyingframes.in).
set -e
cd "$(dirname "$0")"
python3 src/build.py
rm -rf dist && mkdir dist
cp -r assets index.html services.html content.html sponsor.html about.html privacy.html 404.html \
  construction-progress-updates.html promotional-videos.html property-tours.html land-and-plot-videos.html \
  stock-aerial-footage.html 360-views.html buy-sell.html promotion.html blog*.html sitemap.xml robots.txt .htaccess dist/
# own website stats (tracker, private /stats page, daily email script, location data)
mkdir -p dist/api && cp api/_stats_lib.php api/hit.php api/stats.php api/stats-report.php dist/api/ && cp -r api/geo dist/api/
sed -i '/<meta name="claude:search"/d' dist/*.html
# YouTube Data API key, restricted to flyingframes.in in Google Cloud
sed -i "s|window.FF_YT_KEY = '';|window.FF_YT_KEY = 'AIzaSyDyNHyQyz3AsQ8FMThDeL8lgNMOihDwRaY';|" dist/assets/site.js
python3 clean_urls.py dist
python3 add_ga.py dist
# cache-busting: version CSS/JS links by content hash so browsers fetch new styles after each change
CSSV=$(md5sum dist/assets/site.css | cut -c1-8); JSV=$(md5sum dist/assets/site.js | cut -c1-8)
sed -i "s|assets/site.css\"|assets/site.css?v=$CSSV\"|g; s|assets/site.js\"|assets/site.js?v=$JSV\"|g" dist/*.html
echo "dist ready"
