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


TITLE='Subtitle Glossary and Brand Name Finder for SRT'
def execute(folder,out):
    terms=list(dict.fromkeys(t.strip() for t in read(local(folder,'terms.txt')).splitlines() if t.strip()))
    cues=re.split(r'\n\s*\n',read(local(folder,'clip.srt')).strip())
    need(terms and cues,'Empty list')
    rows=[]
    for part in cues:
        l=part.splitlines()
        need(len(l)>=3 and '-->' in l[1] and l[0].strip().isdigit(),'Use numbered SRT')
        text=' '.join(l[2:])
        for term in terms:
            for m in re.finditer(r'(?<!\w)'+re.escape(term)+r'(?!\w)',text,flags=re.I):
                rows.append(dict(status='OK' if term==m[0] else 'CHECK',term=term,found=m[0],cue=l[0],time=l[1].split('-->')[0].strip(),context=text))
    for term in terms:
        if not any(r['term']==term for r in rows):rows.append(dict(status='CHECK',term=term,found='not found',cue='',time='',context=''))
    save(out,rows,f"{len(terms)} terms · {sum(r['status']=='CHECK' for r in rows)} items to review")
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
