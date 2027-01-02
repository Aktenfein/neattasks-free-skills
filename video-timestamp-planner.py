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
def combine(cuts, mode):
    need(mode in ('overlap', 'touching'), 'merge must be overlap or touching')
    groups = []
    markers = []
    total = 0
    for name, a, b in cuts:
        start, stop = round(a * 1000), round(b * 1000)
        total += stop - start
        previous = groups[-1] if groups else None
        if previous is None or start > previous[2] or (start == previous[2] and mode == 'overlap'):
            groups.append([f'part-{len(groups)+1:04d}', start, stop])
        else:
            previous[2] = max(previous[2], stop)
        label, base, _ = groups[-1]
        markers.append([label, name, a, b, (start-base)/1000, (stop-base)/1000])
    unique = sum(b-a for _, a, b in groups)
    report('merged.csv', ['name','start','end'], ([key,a/1000,b/1000] for key,a,b in groups))
    report('marker-map.csv', ['part','name','source_start','source_end','local_start','local_end'], markers)
    return dict(mode=mode, parts=len(groups), unique_seconds=unique/1000,
                extra_seconds=(total-unique)/1000, mapped=len(markers))

def main():
    data=rows(job['markers'],['name','start','end'])
    duration=num(job['duration'],.1,359999.999)
    seen=set()
    cuts=[]
    for k,row in enumerate(data,2):
        key=row['name'].strip()
        need(re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9_-]{0,71}',key) and key.lower() not in seen and not re.fullmatch('CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9]',key,re.I),'Use unique, simple portable names at row '+str(k))
        seen.add(key.lower())
        a,b=[round(seconds(row[n]),3) for n in ('start','end')]
        need(0<=a and a+.1<=b+1e-8 and b<=duration,'Invalid clip range at row '+str(k))
        cuts.append([key,a,b])
    cuts.sort(key=lambda c:c[1])
    end=0
    conflicts=[]
    for k,a,b in cuts:
        if a<end:conflicts.append(k)
        end=max(b,end)
    if 'merge' in job:need(job['merge'] in ('overlap','touching'), 'merge must be overlap or touching')
    report('cuts.csv',['name','start','end'],cuts)
    write('preview.txt','\n'.join(f'{stamp(a)}   {stamp(b)}   {k}' for k,a,b in cuts))
    run_info={'count':len(cuts),'sum_clip_seconds':round(sum(b-a for k,a,b in cuts),3),'overlap_review':conflicts,'cuts':cuts}
    if 'merge' in job:run_info['merge']=combine(cuts,job['merge'])
    return run_info

if __name__=="__main__":
    try: run()
    except (ValueError,TypeError,KeyError,OSError,csv.Error,OverflowError,IndexError) as exc:raise SystemExit("Check your inputs or output path: "+str(exc))
