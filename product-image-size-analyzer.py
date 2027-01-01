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
from PIL import Image
def geometry(w,h,tw,th):
    # Decide using integers. Never hide a small cut by rounding it to zero.
    delta=w*th-h*tw
    side='left and right' if delta>0 else 'top and bottom' if delta<0 else 'none'
    edge=abs(delta)/(2*(th if delta>0 else tw))
    loss=100*abs(delta)/max(w*th,h*tw)
    return dict(crop_edges=side,source_px_per_edge=round(edge,6),
                area_lost_pct=round(loss,6),scale=round(max(tw/w,th/h),8),
                needs_upscale=tw>w or th>h)

def cover_report(data, target, metadata):
    """Measure centered object-fit: cover in oriented source coordinates."""
    need(isinstance(target,dict) and set(target)=={'width','height'},
         'Use cover with just width and height in pixels')
    tw=integer(target['width'],1,30000)
    th=integer(target['height'],1,30000)
    checks=[]
    for r in data:
        w,h=r['width'],r['height']
        sw,sh,tag=metadata[r['file']]
        normal=geometry(w,h,tw,th)
        stored=geometry(sw,sh,tw,th)
        checks.append(dict(file=r['file'],width=w,height=h,target_width=tw,target_height=th,
                           **normal,exif_orientation=tag,stored_width=sw,stored_height=sh,
                           framing_changes=normal!=stored,
                           **{'if_ignored_'+key:value for key,value in stored.items()}))
    report('cover.csv',checks[0].keys(),[r.values() for r in checks])
    return dict(width=tw,height=th,cropped=sum(r['crop_edges']!='none' for r in checks),
                upscaled=sum(r['needs_upscale'] for r in checks),
                framing_changes=sum(r['framing_changes'] for r in checks),images=checks)

def main():
    files=job['images']
    need(isinstance(files,list) and 1<=len(files)<=500,'Provide 1 to 500 images')
    data=[]
    metadata={}
    limit=integer(job.get('limit_kb',250),1,100000)
    short=integer(job.get('short_side',800),1,30000)
    for f in files:
        p=source(f)
        with Image.open(p) as im:
            w,h=im.size
            tag=im.getexif().get(274)
            metadata[f]=(w,h,tag if type(tag) is int and 1<=tag<=8 else None)
            if tag in (5,6,7,8):w,h=h,w
            fmt=im.format
        with Image.open(p) as im:im.verify()
        n=p.stat().st_size
        reasons=[]
        if n>1000*limit:reasons.append('large file')
        if min(w,h)<short:reasons.append('small dimensions')
        data.append(dict(file=f,width=w,height=h,format=fmt,bytes=n,review=' / '.join(reasons)))
    data.sort(key=lambda r:r['bytes'],reverse=True)
    result={'images':data,'bytes':sum(r['bytes'] for r in data),'review_count':sum(bool(r['review']) for r in data)}
    if 'cover' in job:
        result['cover']=cover_report(data,job['cover'],metadata)
    report('images.csv',data[0].keys(),[r.values() for r in data])
    return result

if __name__=="__main__":
    try: run()
    except (ValueError,TypeError,KeyError,OSError,csv.Error,OverflowError,IndexError) as exc:raise SystemExit("Check your inputs or output path: "+str(exc))
