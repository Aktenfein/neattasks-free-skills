"""Offline NeatTasks check. Write into a new folder only."""
import argparse, csv, html, io, json, math, re, subprocess, sys
from pathlib import Path
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction

def need(ok,msg):
    if not ok: raise ValueError(msg)
def local(folder,name):
    need(folder.is_dir() and name and name not in ('.','..') and not re.search(r'[\\/:*?"<>|\x00-\x1f]',name) and name==name.strip(),'Use a local filename only')
    p=folder/name
    need(not p.is_symlink() and p.resolve().parent==folder.resolve(),'Expected regular files in the chosen folder')
    return p
def run(*cmd):
    r=subprocess.run(list(map(str,cmd)),capture_output=True,encoding='utf8',errors='replace',timeout=900)
    need(not r.returncode,'Media tool failed. Check input and codecs. '+r.stderr[-180:])
    return r
def probe(p):
    need(p.is_file() and not p.is_symlink(),'File missing or symlink')
    return json.loads(run('ffprobe','-v','error','-protocol_whitelist','file','-show_format','-show_streams','-of','json',p.resolve()).stdout)
def media(p,*args):
    return run('ffmpeg','-hide_banner','-nostdin','-nostats','-xerror','-protocol_whitelist','file','-i',p.resolve(),*args,'-f','null','-').stderr
def safe(v):
    return "'"+v if isinstance(v,str) and (v.lstrip().startswith(('=','-','+','@')) or v.startswith(('\t','\r'))) else v
def save(out,rows,note):
    need(rows,'No results to report')
    out.mkdir(parents=True,exist_ok=False)
    (out/'results.json').write_text(json.dumps(dict(summary=note,rows=rows),ensure_ascii=False,indent=2),encoding='utf8')
    cols=list(rows[0])
    with (out/'review.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        csvcols=[c for c in cols if c!="proof"]
        w.writerow(csvcols)
        w.writerows([[safe(r[k]) for k in csvcols] for r in rows])
    def e(v):return html.escape(str(v))
    def cell(k,v):
        if k=='proof' and re.fullmatch(r'data:image/jpeg;base64,[A-Za-z0-9+/=]+',str(v)):
            return '<img width="128" alt="Proof" src="'+v+'">'
        return e(v)
    table='<tr>'+''.join('<th>'+e(c.replace('_',' '))+'</th>' for c in cols)+'</tr>'
    for r in rows:
        table+='<tr class="'+e(r.get('status',''))+'">'+''.join('<td>'+cell(c,r[c])+'</td>' for c in cols)+'</tr>'
    doc="""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>"""+e(TITLE)+"""</title><style>
    body{margin:4%;font:16px/1.5 system-ui;color:#143633;background:#f4f6f1}small{font-weight:bold;letter-spacing:2px}h1{font-size:36px;margin:.3em 0}main{overflow:auto;background:white;border-radius:12px}table{border-collapse:collapse;width:100%;text-align:left}td,th{padding:14px;border-bottom:1px solid #e4ede8;max-width:480px;overflow-wrap:anywhere}th{background:#153b35;color:white;text-transform:capitalize}tr.HOLD,tr.CHECK{background:#fff1db}tr.OK td:first-child{color:#147358}td:first-child{font-weight:bold}img{object-fit:contain;max-height:144px}</style>
    <small>NEATTASKS &nbsp; / &nbsp; LOCAL REVIEW</small><h1>"""+e(TITLE)+'</h1><p>'+e(note)+'</p><main><table>'+table+'</table></main>'
    (out/'index.html').write_text(doc,encoding='utf8')
    print(note)


TITLE='Audio Silence Map for WAV Files'
def execute(folder,out):
    p=local(folder,'episode.wav')
    need(probe(p)['streams'][0]['codec_type']=='audio','Expected audio')
    log=media(p,'-vn','-af','silencedetect=n=-40dB:d=0.5')
    rows=[]
    start=None
    for kind,t in re.findall(r'silence_(start|end):\s+([\d.]+(?:e[+-]?\d+)?)',log):
        if kind=='start':start=float(t)
        elif start is not None:
            rows.append(dict(status='CHECK',start_s=round(start,3),end_s=round(float(t),3),duration_s=round(float(t)-start,3)))
            start=None
    save(out,rows or [dict(status='OK',start_s='',end_s='',duration_s='')],f'{len(rows)} quiet spans at -40 dB or below')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=TITLE)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path,help='New folder')
    parser.add_argument('--channels',action='store_true',help='Make left, right and shared stereo WAV labels')
    args=parser.parse_args()
    try:
        need(not args.output.exists(),'Choose a new output directory')
        if args.channels:
            from channels import review
            review(local(args.source,'episode.wav'),args.output,probe,media,save)
        else:
            execute(args.source,args.output)
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,OverflowError,OSError,subprocess.TimeoutExpired,csv.Error) as err:
        parser.exit(2,'Check failed. '+str(err)+'\n')
