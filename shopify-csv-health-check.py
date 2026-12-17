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
def main():
    from collections import defaultdict
    path=source(job['csv'])
    with path.open(encoding='utf-8-sig',newline='') as h:
        head=next(csv.reader(h),[])
    sku=job.get('sku','SKU')
    loc=job.get('location','Location')
    qty=job.get('quantity','On hand (new)')
    if not any(k in head for k in [sku,loc,qty]):
        raise ValueError('Check your delimiter and specify the headers in the job')
    need(len({sku,loc,qty})==3,'Choose three different columns')
    data=rows(job['csv'],[sku,loc,qty])
    seen=defaultdict(list)
    issues=[]
    for n,r in enumerate(data,2):
        s,l,q=(r[k].strip() for k in [sku,loc,qty])
        if not s or not l:issues.append([n,s,l,'missing SKU or location'])
        else:seen[(s,l)].append(n)
        if r[sku]!=s or r[loc]!=l:issues.append([n,s,l,'outer whitespace in a key'])
        if not re.fullmatch(r'-?[0-9]+',q):issues.append([n,s,l,'blank or non-integer quantity'])
        elif int(q)<0:issues.append([n,s,l,'review negative stock'])
    for (s,l),ns in seen.items():
        if len(ns)>1:issues.append([','.join(map(str,ns)),s,l,'repeated key'])
    report('inventory-flags.csv',['rows','sku','location','review'],issues)
    return {'records':len(data),'keys':len(seen),'findings':issues,'scope':'Structural review, not import approval'}

if __name__=="__main__":
    try: run()
    except (ValueError,TypeError,KeyError,OSError,csv.Error,OverflowError,IndexError) as exc:raise SystemExit("Check your inputs or output path: "+str(exc))
