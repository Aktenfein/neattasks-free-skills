from pathlib import Path
import argparse, sys, os, math
p=argparse.ArgumentParser()
p.add_argument('source',type=Path)
p.add_argument('destination',type=Path)
p.add_argument('--mb',type=float,required=True)
a=p.parse_args()
src=a.source.resolve(strict=True)
dst=a.destination.resolve()
if not src.is_file() or dst.exists() or not dst.parent.is_dir():
    p.error('Choose a local file and a new filename in an existing folder.')
import json,subprocess,tempfile
def probe(f):
    m=json.loads(subprocess.check_output(['ffprobe','-v','error','-protocol_whitelist','file','-show_entries','stream=codec_type,duration:format=duration','-of','json',str(f)]))
    v=next((s for s in m['streams'] if s['codec_type']=='video'),None)
    if not v:p.error('No video stream.')
    sec=float(v.get('duration') or m['format']['duration'])
    if not math.isfinite(sec) or sec<=0:p.error('Invalid duration.')
    return sec,any(s['codec_type']=='audio' for s in m['streams'])
if dst.suffix.lower()!='.mp4':p.error('Use an .mp4 filename.')
duration,audio=probe(src)
cmd=['ffmpeg','-nostdin','-v','error','-n','-protocol_whitelist','file','-i',str(src),'-map','0:v:0','-map','0:a:0?','-map_metadata','-1','-map_chapters','-1','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2','-c:v','libx264','-threads','4','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-ac','2','-b:a','96k','-movflags','+faststart']
if not .25<=a.mb<=2000:p.error('Use 0.25 to 2000 decimal MB.')
limit=int(a.mb*1000000)
expected=duration
rate=int(8*min(limit,max(250000,src.stat().st_size))*.88/duration)-(96000 if audio else 0)
if rate<90000:p.error('Raise the limit or use a shorter clip.')
with tempfile.TemporaryDirectory(dir=dst.parent) as td:
    tmp=Path(td)/'compressed.mp4'
    subprocess.run(cmd+['-b:v',str(rate),str(tmp)],check=True)
    if tmp.stat().st_size>limit:p.error('One pass exceeded the limit. Try a shorter input or larger budget.')
    actual, sound=probe(tmp)
    if abs(actual-expected)>0.16 or sound!=audio:p.error('Duration or audio check failed.')
    subprocess.run(['ffmpeg','-v','error','-nostdin','-xerror','-i',str(tmp),'-f','null','-'],check=True)
    import shutil
    with tmp.open('rb') as r,dst.open('xb') as w:shutil.copyfileobj(r,w)
print(dst.name, dst.stat().st_size, 'bytes', round(actual,3), 'seconds', 'audio' if sound else 'silent')
