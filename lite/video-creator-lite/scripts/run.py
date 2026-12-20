from pathlib import Path
import argparse, sys, os, math
p=argparse.ArgumentParser()
p.add_argument('source',type=Path)
p.add_argument('destination',type=Path)
p.add_argument('--start',required=True,type=float)
p.add_argument('--end',required=True,type=float)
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
if not 0<=a.start<a.end<=duration:p.error('Use start and end seconds inside the clip.')
expected=a.end-a.start
with tempfile.TemporaryDirectory(dir=dst.parent) as td:
    tmp=Path(td)/'cut.mp4'
    subprocess.run(cmd+['-ss',str(a.start),'-t',str(expected),'-crf','18',str(tmp)],check=True)
    actual, sound=probe(tmp)
    if abs(actual-expected)>0.16 or sound!=audio:p.error('Duration or audio check failed.')
    subprocess.run(['ffmpeg','-v','error','-nostdin','-xerror','-i',str(tmp),'-f','null','-'],check=True)
    import shutil
    with tmp.open('rb') as r,dst.open('xb') as w:shutil.copyfileobj(r,w)
print(dst.name, dst.stat().st_size, 'bytes', round(actual,3), 'seconds', 'audio' if sound else 'silent')
