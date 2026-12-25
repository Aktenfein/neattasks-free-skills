"""Offline NeatTasks check. Write into a new folder only."""
import argparse, csv, html, io, json, math, re, subprocess, sys
from pathlib import Path
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction

def need(ok,msg):
    if not ok: raise ValueError(msg)
def read(p):
    need(p.is_file() and p.stat().st_size<=16000000,'Expected a text file up to 16 MB')
    return p.read_text(encoding='utf-8-sig')
def local(folder,name):
    need(folder.is_dir() and name and name not in ('.','..') and not re.search(r'[\\/:*?"<>|\x00-\x1f]',name) and name==name.strip(),'Use a local filename only')
    p=folder/name
    need(not p.is_symlink() and p.resolve().parent==folder.resolve(),'Expected regular files in the chosen folder')
    return p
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


TITLE='YouTube Chapter Timestamp Checker'
def duration_ms(raw):
    """Whole seconds or a clock, with an optional millisecond part."""
    need(re.fullmatch(r'(?:(?:[0-9]+:)?[0-9]+:[0-5][0-9]|[0-9]+)(?:\.[0-9]{1,3})?', raw),
         'Use a duration in seconds, MM:SS or H:MM:SS with up to three decimals')
    clock, _, fraction = raw.partition('.')
    parts = [int(x) for x in clock.split(':')]
    need(len(parts) != 3 or parts[1] < 60, 'Minutes in an hour clock must be under 60')
    value = sum(v * 60**i for i, v in enumerate(reversed(parts))) * 1000 + int(fraction.ljust(3, '0'))
    need(value > 0, 'Use a positive video duration')
    return value

def seconds_text(ms):
    return f'{ms//1000}.{ms%1000:03d}'.rstrip('0').rstrip('.')

def execute(folder,out,end_ms=None):
    lines=[x.strip() for x in read(local(folder,'chapters.txt')).splitlines() if x.strip()]
    need(lines,'Empty chapter list')
    rows=[]
    for i,line in enumerate(lines):
        match=re.fullmatch(r'((?:\d+:)?\d+:\d\d)\s+(.+)',line)
        need(match,'Use MM:SS Title or H:MM:SS Title')
        num=list(map(int,match[1].split(':')))
        need(all(v<60 for v in num[1:]),'Bad chapter clock')
        stamp=sum(x*60**n for n,x in enumerate(reversed(num)))
        issues=[]
        if i==0 and stamp!=0:issues.append('start at 00:00')
        if len(lines)<3:issues.append('need 3 chapters')
        if i and stamp-rows[-1]['seconds']<10:issues.append('gap under 10s' if stamp>rows[-1]['seconds'] else 'check order')
        if end_ms is not None:
            left = end_ms - stamp * 1000
            if left <= 0:
                issues.append('start at or beyond video end')
            elif i == len(lines)-1 and left < 10000:
                issues.append(f'last chapter lasts {seconds_text(left)}s (minimum 10s)')
        rows.append(dict(status='CHECK' if issues else 'OK',time=match[1],title=match[2],seconds=stamp,note=', '.join(issues) or 'clear'))
    summary=f"{len(rows)} chapters · {sum(r['status']=='CHECK' for r in rows)} flagged"
    if end_ms is not None:
        summary+=f' · Video length {seconds_text(end_ms)}s'
        if left > 0:
            summary+=f' · Final entry to end {seconds_text(left)}s'
        for row in rows:
            row['remaining_ms']=end_ms - row['seconds'] * 1000
    save(out,rows,summary)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=TITLE)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path,help='New folder')
    parser.add_argument('--duration',help='Total video length in seconds, MM:SS or H:MM:SS, e.g. 01:08.500')
    args=parser.parse_args()
    try:
        need(not args.output.exists(),'Choose a new output directory')
        execute(args.source,args.output,duration_ms(args.duration) if args.duration is not None else None)
    except (ValueError,TypeError,KeyError,IndexError,ArithmeticError,OverflowError,OSError,subprocess.TimeoutExpired,csv.Error) as err:
        parser.exit(2,'Check failed. '+str(err)+'\n')
