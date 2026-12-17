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
import subprocess
def main():
    from fractions import Fraction
    files=job['videos']
    need(isinstance(files,list) and 1<=len(files)<=300,'Use a list of 1 to 300 clips')
    result=[]
    for f in files:
        p=source(f)
        data=json.loads(subprocess.check_output(['ffprobe','-v','error','-protocol_whitelist','file','-select_streams','V:0','-show_entries','stream=width,height,avg_frame_rate,codec_name,sample_aspect_ratio:stream_tags=rotate:stream_side_data=rotation:format=duration','-of','json',str(p)]))
        need(data['streams'],'No video stream in '+p.name)
        s=data['streams'][0]
        rot=int(next((r['rotation'] for r in s.get('side_data_list',[]) if 'rotation' in r),s.get('tags',{}).get('rotate',0)))
        need(rot%90==0,'Non-right-angle rotation needs manual inspection')
        w,h=s['width'],s['height']
        sar=s.get('sample_aspect_ratio','1:1')
        ratio=Fraction(w,h)*(Fraction(sar.replace(':','/')) if sar not in ('N/A','0:1') else 1)
        if rot%180:w,h,ratio=h,w,1/ratio
        rate=s.get('avg_frame_rate')
        result.append(dict(file=f,width=w,height=h,rotation=rot,display_ratio=str(ratio).replace('/',':') if ratio!=1 else '1:1',layout='square' if ratio==1 else 'portrait' if ratio<1 else 'landscape',fps=round(float(Fraction(rate)),3) if rate and rate!='0/0' else None,codec=s['codec_name'],seconds=data.get('format',{}).get('duration')))
    report('resolution.csv',result[0].keys(),[r.values() for r in result])
    return {'videos':result}

if __name__=="__main__":
    try: run()
    except (ValueError,TypeError,KeyError,OSError,csv.Error,OverflowError,IndexError) as exc:raise SystemExit("Check your inputs or output path: "+str(exc))
