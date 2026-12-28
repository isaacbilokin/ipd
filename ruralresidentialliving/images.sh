#!/bin/sh
# Rebuild all images from the map drawing
set -e; cd "$(dirname "$0")"; python3 build.py
node shots.js "$(python3 -c "import json,content as c,mapart as m;print(json.dumps([[g['slug'],*m.FEAT[g['feat']][5:]] for g in c.G]))")"
python3 - <<'P'
from PIL import Image;import glob,os
os.makedirs('src/img/guides',exist_ok=True)
for f in glob.glob('/tmp/crops/*.png'):
    n=os.path.basename(f)[:-4];i=Image.open(f).convert('RGB')
    if n=='og': i.save('src/img/og.jpg',quality=85)
    else: i.save(f'src/img/guides/{n}.webp',quality=82);i.save(f'src/img/guides/{n}.jpg',quality=82)
P
python3 build.py
