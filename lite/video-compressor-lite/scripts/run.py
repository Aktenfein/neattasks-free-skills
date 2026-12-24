from pathlib import Path
import argparse, sys, os, math
p=argparse.ArgumentParser()
p.add_argument('source',type=Path)
p.add_argument('destination',type=Path)
p.add_argument('--mb',type=float,required=True)
p.add_argument('--audio-track',type=int,help='One-based audio position, overrides the default track')
a=p.parse_args()
src=a.source.resolve(strict=True)
dst=a.destination.resolve()
if not src.is_file() or dst.exists() or not dst.parent.is_dir():
    p.error('Choose a local file and a new filename in an existing folder.')
import json,subprocess,tempfile
def probe(f):
    m=json.loads(subprocess.check_output(['ffprobe','-v','error','-protocol_whitelist','file','-show_entries','stream=codec_type,duration:stream_disposition=default:stream_tags=language:format=duration','-of','json',str(f)]))
    v=next((s for s in m['streams'] if s['codec_type']=='video'),None)
    if not v:p.error('No video stream.')
    sec=float(v.get('duration') or m['format']['duration'])
    if not math.isfinite(sec) or sec<=0:p.error('Invalid duration.')
    return sec,[s for s in m['streams'] if s['codec_type']=='audio']
if dst.suffix.lower()!='.mp4':p.error('Use an .mp4 filename.')
duration,tracks=probe(src)
audio=bool(tracks)
if a.audio_track is not None:
    if not 1<=a.audio_track<=len(tracks):p.error('Audio track missing. Count audio tracks from 1.')
    idx=a.audio_track-1
elif len(tracks)>1:
    defaults=[n for n,s in enumerate(tracks) if s.get('disposition',{}).get('default')==1]
    if len(defaults)!=1:p.error('No single default audio track. Choose --audio-track N.')
    idx=defaults[0]
else:
    idx=0
def language(s):
    tag=s.get('tags',{}).get('language','').lower()
    return tag if len(tag)==3 and tag.isascii() and tag.isalpha() else 'und'
tag=language(tracks[idx]) if audio else 'und'
selection=['-map',f'0:a:{idx}','-metadata:s:a:0','language='+tag,'-disposition:a:0','default'] if audio else ['-an']
cmd=['ffmpeg','-nostdin','-v','error','-n','-protocol_whitelist','file','-i',str(src),'-map','0:v:0','-map_metadata','-1',*selection,'-map_chapters','-1','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2','-c:v','libx264','-threads','4','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-ac','2','-b:a','96k','-movflags','+faststart']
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
    if abs(actual-expected)>0.16 or len(sound)!=int(audio) or (audio and language(sound[0])!=tag):p.error('Duration or audio check failed.')
    subprocess.run(['ffmpeg','-v','error','-nostdin','-xerror','-i',str(tmp),'-f','null','-'],check=True)
    import shutil
    with tmp.open('rb') as r,dst.open('xb') as w:shutil.copyfileobj(r,w)
if audio:print('Source audio track',idx+1,tag)
print(dst.name, dst.stat().st_size, 'bytes', round(actual,3), 'seconds', 'audio' if sound else 'silent')
