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
def sheet(p,fields):
    d=csv.DictReader(io.StringIO(read(p)))
    need(d.fieldnames and set(fields.split()) <= set(d.fieldnames) and len(d.fieldnames)==len(set(d.fieldnames)),'Expected unique CSV headers including '+fields)
    rows=list(d)
    need(0<len(rows)<=50000 and all(None not in row and None not in row.values() for row in rows),'Empty or malformed CSV')
    return rows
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


TITLE='Search Console Brand and Nonbrand Query Split'
def execute(folder,out):
    terms=[s.casefold().strip() for s in read(local(folder,'brands.txt')).splitlines() if s.strip()]
    need(terms,'Supply brand terms')
    rows=[]
    totals=Counter()
    for r in sheet(local(folder,'queries.csv'),'query clicks impressions'):
        q=r['query'].strip()
        c,n=int(r['clicks']),int(r['impressions'])
        need(q and 0<=c<=n,'Check query, clicks and impressions')
        term=next((x for x in terms if re.search(r'(?<!\w)'+re.escape(x)+r'(?!\w)',q.casefold())),'')
        group='branded' if term else 'non-brand'
        totals[group]+=c
        rows.append(dict(segment=group,query=q,matched=term,clicks=c,impressions=n,CTR=round(c*100/n,2) if n else ''))
    save(out,rows,f"{totals['branded']} branded clicks · {totals['non-brand']} other clicks")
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
