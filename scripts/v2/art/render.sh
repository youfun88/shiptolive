#!/bin/sh
# Re-render the English figure art: sh scripts/v2/art/render.sh (from repo root)
set -e
cd "$(dirname "$0")"
TMP=$(mktemp -d)
OUT=../../../assets/v2/img/svc
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for n in listings_map_en svc_geo_en you_questions_en; do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --window-size=960,520 --virtual-time-budget=2000 --screenshot="$TMP/$n.png" "file://$PWD/$n.html" >/dev/null 2>&1
  python3 -c "from PIL import Image; Image.open('$TMP/$n.png').convert('RGB').crop((0,0,960,520)).save('$OUT/$n.jpg',quality=86,optimize=True,progressive=True)"
  rm -f "$TMP/$n.png"
done
rmdir "$TMP"
ls -l $OUT/*_en.jpg
