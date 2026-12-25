from pathlib import Path
import argparse, sys, os, math
p=argparse.ArgumentParser()
p.add_argument('source',type=Path)
p.add_argument('destination',type=Path)
p.add_argument('--title',required=True)
p.add_argument('--trim-alpha', action='store_true',help='Center the visible content by removing only transparent outer margins.')
a=p.parse_args()
src=a.source.resolve(strict=True)
dst=a.destination.resolve()
if not src.is_file() or dst.exists() or not dst.parent.is_dir():
    p.error('Choose a local file and a new filename in an existing folder.')
from PIL import Image,ImageOps,ImageDraw,ImageFont
if dst.suffix.lower()!='.png' or not a.title.strip() or len(a.title)>70:p.error('Use a title of 1–70 characters and a new PNG.')
with Image.open(src,formats=['JPEG','PNG','WEBP']) as photo:
    if photo.width*photo.height>40000000:p.error('Choose a smaller source.')
    im=ImageOps.exif_transpose(photo).convert('RGBA')
    box=im.getchannel('A').getbbox()
    if box is None:p.error('The photo is fully transparent. Choose a visible product image.')
    if a.trim_alpha:
        print('Visible bounds (left, top, right, bottom):',*box)
        im=im.crop(box)
    im.thumbnail((1440,940),Image.Resampling.LANCZOS)
out=Image.new('RGB',(1600,1200),'#f4f2ea')
out.paste(im,((1600-im.width)//2,56+(940-im.height)//2),im)
draw=ImageDraw.Draw(out)
for size in range(84,26,-2):
    font=ImageFont.load_default(size=size)
    if draw.textlength(a.title,font=font)<1460:break
else:p.error('Shorten the title.')
draw.text((800,1090),a.title,fill='#143831',font=font,anchor='mm')
with dst.open('xb') as handle:out.save(handle,'PNG')
print(dst.name,'1600 x 1200 PNG')
