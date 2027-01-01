from pathlib import Path
import argparse, sys, os, math
p=argparse.ArgumentParser()
p.add_argument('source',type=Path)
p.add_argument('destination',type=Path)
p.add_argument('--title',required=True)
p.add_argument('--text',required=True)
a=p.parse_args()
src=a.source.resolve(strict=True)
dst=a.destination.resolve()
if not src.is_file() or dst.exists() or not dst.parent.is_dir():
    p.error('Choose a local file and a new filename in an existing folder.')
import html,base64
if dst.suffix.lower()!='.html' or not a.title.strip() or not a.text.strip():p.error('Supply a title, description and new .html file.')
if src.stat().st_size>12000000:p.error('Choose a JPEG, PNG or WebP under 12 MB.')
data=src.read_bytes()
mime='jpeg' if data.startswith(bytes.fromhex('ffd8ff')) else 'png' if data.startswith(bytes.fromhex('89504e470d0a1a0a')) else 'webp' if data[:4]==b'RIFF' and data[8:12]==b'WEBP' else ''
if not mime:p.error('Use JPEG, PNG or WebP.')
def has_container(data,kind):
    # Lightweight envelope checks only. Inspect the decoded image in a browser.
    if kind=='jpeg':
        return (b'\xff\xda' in data[2:] and b'\xff\xd9' in data[data.index(b'\xff\xda',2)+2:])
    if kind=='webp':
        end=int.from_bytes(data[4:8],'little')+8
        if end>len(data):return False
        i=12
        image=False
        while i+8<=end:
            length=int.from_bytes(data[i+4:i+8],'little')
            if data[i:i+4] in (b'VP8 ',b'VP8L',b'ANMF') and length>=5:image=True
            i+=8+length+(length%2)
        return i==end and image
    import zlib
    i=8
    payload=False
    while i+12<=len(data):
        length=int.from_bytes(data[i:i+4],'big')
        name=data[i+4:i+8]
        if i==8 and (name!=b'IHDR' or length!=13):return False
        end=i+8+length
        if end+4>len(data) or zlib.crc32(data[i+4:end])!=int.from_bytes(data[end:end+4],'big'):return False
        if name==b'IDAT' and length:payload=True
        if name==b'IEND':return payload and length==0
        i=end+4
    return False
if not has_container(data,mime):p.error('Incomplete or damaged photo. Export a fresh copy and inspect it before sharing.')
title=html.escape(a.title.strip())
copy=html.escape(a.text.strip())
body='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>'''+title+'''</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f7f4ed;color:#232521;font:18px/1.5 system-ui}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));align-items:center;max-width:1300px;min-height:100vh;margin:auto}img{display:block;width:100%;max-height:90vh;object-fit:contain}section{padding:9%;overflow-wrap:anywhere}h1{font:normal clamp(48px,6vw,92px)/1 Georgia;letter-spacing:-.05em;margin:.4em 0}small{font-size:12px;letter-spacing:.14em}</style>
<main><img alt="'''+title+'''" src="data:image/'''+mime+';base64,'+base64.b64encode(data).decode()+'''"><section><small>PRODUCT PREVIEW</small><h1>'''+title+'</h1><p>'+copy+'</p></section></main></html>'
with dst.open('x',encoding='utf8') as f:f.write(body)
print(dst.name,dst.stat().st_size,'bytes')
