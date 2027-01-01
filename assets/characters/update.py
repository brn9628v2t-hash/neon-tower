"""Run with Python + Pillow after editing sprite PNGs. No game rebuild required."""
from pathlib import Path
from PIL import Image
import json
root=Path(__file__).resolve().parent
manifest=json.loads((root/'manifest.json').read_text())
count=0
for char in manifest['characters'].values():
 for action,anim in char['animations'].items():
  path=root/anim['file']
  source=path.with_suffix('.png')
  im=Image.open(source).convert('RGBA')
  expected=(manifest['frameWidth']*anim['frames'],manifest['frameHeight'])
  if im.size!=expected:
   raise ValueError(f'{source.name}: expected {expected}, got {im.size}')
  if im.getextrema()[3][0]!=0:
   raise ValueError(f'{source.name}: transparent background required')
  im.save(path,lossless=True)
  count+=1
print(f'Updated {count} animation sheets')
