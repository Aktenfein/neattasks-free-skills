"""NeatTasks. Read local inputs and produce a separate, verifiable result."""
from pathlib import Path
import math, json, csv, re, sys, itertools
def need(test,why):
    if not test:raise ValueError(why)
def num(x,lo=0,hi=86400):
    need(type(x) in (float,int,str),'Expected a number')
    n=float(x)
    need(math.isfinite(n) and lo<=n<=hi,f'Expected a number between {lo} and {hi}')
    return n
def integer(x,lo,hi):
    need(type(x) is int and lo<=x<=hi,f'Use a whole number between {lo} and {hi}')
    return x
def source(x):
    p=(root/x).resolve()
    need(p.is_file(),f'File not found: {p.name}')
    return p
def read(x):
    return source(x).read_text('utf-8-sig')
def write(f,s):
    with (out/f).open('x',encoding='utf8',newline='') as h:h.write(s)
def save(f,data):write(f,json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
def rows(name,keys):
    with source(name).open(encoding='utf-8-sig',newline='') as h:
        rd=csv.DictReader(h,strict=True)
        headers=rd.fieldnames or []
        need(len(set(headers))==len(headers) and all(k.strip() for k in headers) and all(k in headers for k in keys),'Expected unique CSV columns including '+', '.join(keys))
        data=list(itertools.islice(rd,100001))
    need(0<len(data)<=100000,'Use 1 to 100000 rows')
    need(all(None not in row and None not in row.values() for row in data),'A row has the wrong number of columns')
    return data
def report(file,headers,values):
    def plain(v):
        return "'"+v if isinstance(v,str) and re.match(r'^\s*[=+@\-]',v) else v
    with (out/file).open('x',encoding='utf-8-sig',newline='') as h:
        writer=csv.writer(h)
        writer.writerow([plain(x) for x in headers])
        for r in values:writer.writerow([plain(x) for x in r])
def run():
    global job,out,root
    need(len(sys.argv)==3,'Usage: python scripts/run.py job.json fresh-output-directory')
    file=Path(sys.argv[1]).resolve()
    job=json.loads(file.read_text('utf-8-sig'))
    need(isinstance(job,dict),'Expected a job object')
    root=file.parent
    out=Path(sys.argv[2]).resolve()
    out.mkdir(parents=True,exist_ok=False)
    data=main()
    save('result.json',data)
    print(out/'result.json')
def seconds(v):
    parts=str(v).strip().replace(',','.').split(':')
    if len(parts)==1:return num(parts[0],0,359999.999)
    need(len(parts) in (2,3) and all(p.isdigit() for p in parts[:-1]),'Expected seconds or HH:MM:SS.mmm')
    return (num(parts[0],0,99)*3600 if len(parts)==3 else 0)+num(parts[-2],0,59)*60+num(parts[-1],0,59.999)
def stamp(t):
    m,s=divmod(round(t*1000),60000)
    return f'{m//60:02}:{m%60:02}:{s//1000:02},{s%1000:03}'
def blocks(name):
    for k,b in enumerate(re.split(r'\n(?:[ \t]*\n)+',read(name).strip()),1):
        lines=b.splitlines()
        if lines and lines[0].strip().isdigit():lines=lines[1:]
        try:
            need(len(lines)>1 and not any('-->' in t for t in lines[1:]),'Missing text or blank line')
            m=re.fullmatch(r'\s*(\d{2}:\d\d:\d\d[,.]\d{3})\s+-->\s+(\d{2}:\d\d:\d\d[,.]\d{3})\s*',lines[0])
            need(m,'Invalid SRT timestamp line')
            a,b=map(seconds,m.groups())
            need(b>a,'End must be after start')
            yield k,a,b,lines[1:],None
        except ValueError as exc:
            yield k,None,None,[],str(exc)
def main():
    cps=num(job.get('max_cps',20),1,100)
    width=integer(job.get('line_limit',42),8,200)
    found=[]
    end=0
    count=0
    for k,a,b,lines,error in blocks(job['srt']):
        count+=1
        flags=[]
        if error:flags.append(error)
        else:
            if a<end:flags.append('overlap or out of order')
            end=max(b,end)
            plain=[re.sub('<[^>]+>','',s).strip() for s in lines]
            if not ''.join(plain):flags.append('empty text')
            if len(plain)>2:flags.append('more than two lines')
            if max(map(len,plain))>width:flags.append('long line')
            if len(' '.join(plain))/(b-a)>cps:flags.append('fast reading')
        if flags:found.append(dict(block=k,start=a,end=b,issues=flags))
    report('flags.csv',['block','start','end','issues'],[(r['block'],r['start'],r['end'],' | '.join(r['issues'])) for r in found])
    return {'blocks':count,'flagged':found,'max_cps':cps,'line_limit':width}

if __name__=="__main__":
    try: run()
    except (ValueError,TypeError,KeyError,OSError,csv.Error,OverflowError,IndexError) as exc:raise SystemExit("Check your inputs or output path: "+str(exc))
