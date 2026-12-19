"""Offline NeatTasks check. Write into a new folder only."""
import argparse, csv, html, io, json, math, re, subprocess, sys
from pathlib import Path
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction

def need(ok,msg):
    if not ok: raise ValueError(msg)
def run(*cmd):
    r=subprocess.run(list(map(str,cmd)),capture_output=True,encoding='utf8',errors='replace',timeout=900)
    need(not r.returncode,'Media tool failed. Check input and codecs. '+r.stderr[-180:])
    return r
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


TITLE='Podcast LUFS and True Peak Checker'
def execute(folder,out):
    rows=[]
    for p in sorted(folder.iterdir()):
        if p.suffix.lower() not in ('.wav','.mp3','.flac','.m4a') or not p.is_file() or p.is_symlink():continue
        log=media(p,'-vn','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json')
        block=re.search(r'\{\s*"input_i".*?\}',log,re.S)
        need(block,'Missing loudness data')
        stats=json.loads(block[0])
        loud=float(stats['input_i'])
        peak=float(stats['input_tp'])
        rows.append(dict(status='OK' if abs(loud+16)<=1 and peak<=-1.5 else 'CHECK',file=p.name,LUFS=stats['input_i'],dBTP=stats['input_tp'],LRA=stats['input_lra']))
    save(out,rows,f"{len(rows)} files · {sum(r['status']=='CHECK' for r in rows)} outside reference")
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=TITLE)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path,help='New folder')
    args=parser.parse_args()
    try:
        need(not args.output.exists(),'Choose a new output directory')
        execute(args.source,args.output)
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,OverflowError,OSError,subprocess.TimeoutExpired,csv.Error) as err:
        parser.exit(2,'Check failed. '+str(err)+'\n')
