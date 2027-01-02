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
from fractions import Fraction


def shape(ratio):
    return 'square' if ratio == 1 else 'portrait' if ratio < 1 else 'landscape'


def aspect(ratio):
    return f'{ratio.numerator}:{ratio.denominator}'


def check_display(row, stream, ratio, measurement, size):
    angle = row['rotation']
    without = 1 / ratio if angle % 180 else ratio
    change = without != ratio
    player_width = player_height = None
    status = 'not measured'
    if measurement is not None:
        need(type(measurement) is dict and set(measurement) == {'file','bytes','width','height'},
             'Expected a player record for every clip')
        need(measurement['file'] == row['file'] and type(measurement['bytes']) is int
             and measurement['bytes'] == size, 'File name, order or size changed. Measure the clips again.')
        player_width, player_height = measurement['width'], measurement['height']
        if player_width is None and player_height is None:
            status = 'unavailable'
        else:
            for n in (player_width, player_height):
                integer(n, 1, 1000000)
            measured = Fraction(player_width, player_height)
            status = 'ratio matches' if measured == ratio else 'ratio differs'
    if angle % 360 == 180:
        action = 'Check top and bottom even if the frame size agrees'
    elif angle % 180:
        action = 'Check the quarter turn in the destination player'
    else:
        action = ''
    if status == 'ratio differs':
        action = 'Compare player and stream ratios. ' + action
    elif status == 'unavailable':
        action = 'Try a compatible local player. ' + action
    return dict(file=row['file'], stored_width=stream['width'], stored_height=stream['height'],
                sample_aspect=stream.get('sample_aspect_ratio') or 'unknown', rotation=angle,
                display_ratio=aspect(ratio), layout=shape(ratio),
                without_rotation=aspect(without), layout_without_rotation=shape(without),
                layout_changes=change, rotation_present=bool(angle % 360),
                player_width=player_width, player_height=player_height, player_check=status,
                review=action.strip())

def main():
    files=job['videos']
    need(isinstance(files,list) and 1<=len(files)<=300,'Use a list of 1 to 300 clips')
    compare = job.get('orientation_check', False)
    need(type(compare) is bool, 'orientation_check must be true or false')
    player = job.get('player')
    if 'player' in job:
        need(compare and type(player) is list and len(player) == len(files)
             and all(type(x) is dict for x in player), 'Check player records or omit player')
    result, checks = [], []
    for index,f in enumerate(files):
        need(type(f) is str and f.strip(), 'Each clip needs a file path')
        p=source(f)
        data=json.loads(subprocess.check_output(['ffprobe','-v','error','-protocol_whitelist','file','-select_streams','V:0','-show_entries','stream=width,height,avg_frame_rate,codec_name,sample_aspect_ratio:stream_tags=rotate:stream_side_data=rotation:format=duration','-of','json',str(p)]))
        need(data['streams'],'No video stream in '+p.name)
        s=data['streams'][0]
        rot=Fraction(str(next((r['rotation'] for r in s.get('side_data_list',[]) if 'rotation' in r),s.get('tags',{}).get('rotate',0))))
        need(rot%90==0,'Non-right-angle rotation needs manual inspection')
        rot=int(rot)
        w,h=s['width'],s['height']
        need(w>0 and h>0, 'Invalid video dimensions')
        sar=s.get('sample_aspect_ratio','1:1')
        ratio=Fraction(w,h)*(Fraction(sar.replace(':','/')) if sar not in ('N/A','0:1') else 1)
        need(ratio>0, 'Check sample aspect ratio')
        if rot%180:w,h,ratio=h,w,1/ratio
        rate=s.get('avg_frame_rate')
        result.append(dict(file=f,width=w,height=h,rotation=rot,display_ratio=str(ratio).replace('/',':') if ratio!=1 else '1:1',layout='square' if ratio==1 else 'portrait' if ratio<1 else 'landscape',fps=round(float(Fraction(rate)),3) if rate and rate!='0/0' else None,codec=s['codec_name'],seconds=data.get('format',{}).get('duration')))
        if compare:
            checks.append(check_display(result[-1], s, ratio, player[index] if player else None, p.stat().st_size))
    if compare:
        report('orientation.csv',checks[0].keys(),[r.values() for r in checks])
    report('resolution.csv',result[0].keys(),[r.values() for r in result])
    output = {'videos':result}
    if compare:
        output['orientation'] = dict(
            rotated=sum(x['rotation_present'] for x in checks),
            layout_changes=sum(x['layout_changes'] for x in checks),
            player_differences=sum(x['player_check']=='ratio differs' for x in checks),
            unavailable=sum(x['player_check']=='unavailable' for x in checks),
            clips=checks)
    return output

if __name__=="__main__":
    try: run()
    except (ValueError,TypeError,KeyError,OSError,csv.Error,ArithmeticError,IndexError,subprocess.CalledProcessError) as exc:raise SystemExit("Check your inputs or output path: "+str(exc))
