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
def timing(cues):
    # Half-open intervals. Keep original block positions even when the file is unsorted.
    active={}
    pairs=[]
    for start,end,block in sorted(cues,key=lambda x:(x[0],x[2])):
        active={b:e for b,e in active.items() if e>start}
        need(len(pairs)+len(active)<=50000,'More than 50000 overlapping pairs. Check the source timestamps.')
        for other,stop in active.items():
            pairs.append((other,block,start,min(stop,end),min(stop,end)-start))
        active[block]=end
    return pairs

def main():
    cps=num(job.get('max_cps',20),1,100)
    width=integer(job.get('line_limit',42),8,200)
    checks={}
    cues=[]
    previous=None
    backwards=[]
    count=0
    for k,a,b,lines,error in blocks(job['srt']):
        count+=1
        flags=[]
        if error:flags.append(error)
        else:
            start,end=round(a*1000),round(b*1000)
            if previous and start<previous[1]:
                flags.append('out of order')
                backwards.append({'block':k,'previous_block':previous[0]})
            previous=(k,start)
            cues.append((start,end,k))
            plain=[re.sub('<[^>]+>','',s).strip() for s in lines]
            if not ''.join(plain):flags.append('empty text')
            if len(plain)>2:flags.append('more than two lines')
            if max(map(len,plain))>width:flags.append('long line')
            if 1000*len(' '.join(plain))>cps*(end-start):flags.append('fast reading')
        checks[k]=dict(block=k,start=a,end=b,issues=flags)
    pairs=timing(cues)
    for first,second,_,_,_ in pairs:
        for key in (first,second):
            issues=checks[key]['issues']
            if 'overlap' not in issues:issues.append('overlap')
    found=[r for r in checks.values() if r['issues']]
    report('overlaps.csv',['first_block','second_block','start_ms','end_ms','overlap_ms'],pairs)
    report('flags.csv',['block','start','end','issues'],[(r['block'],r['start'],r['end'],' | '.join(r['issues'])) for r in found])
    return {'blocks':count,'flagged':found,'max_cps':cps,'line_limit':width,
            'overlap_pairs':len(pairs),'out_of_order':backwards,'invalid_blocks':count-len(cues)}

if __name__=="__main__":
    try: run()
    except (ValueError,TypeError,KeyError,OSError,csv.Error,OverflowError,IndexError) as exc:raise SystemExit("Check your inputs or output path: "+str(exc))
