"""Compute a single Audacity label track from FFmpeg's independent channel events."""
from collections import defaultdict
from decimal import Decimal
import re

EVENT = re.compile(r'channel:\s*([01])\s*\|\s*silence_(start|end):\s*([0-9.]+(?:e[+-]?\d+)?)')

def merge_events(log):
    changes = defaultdict(list)
    for line in log.splitlines():
        if 'silence_start:' not in line and 'silence_end:' not in line:
            continue
        match = EVENT.search(line)
        if not match:
            raise ValueError('Unsupported FFmpeg channel log. Inspect the WAV manually.')
        lane, kind, value = match.groups()
        changes[Decimal(value)].append((lane,kind))
    active = set()
    last = None
    labels = {'0':'Left quiet', '1':'Right quiet', '01':'Both quiet'}
    result = []
    for t,events in sorted(changes.items()):
        if active and last is not None and t>last:
            label = labels[''.join(sorted(active))]
            result.append(dict(status='CHECK',channels=label,start_s=float(last),
                               end_s=float(t),duration_s=float(t-last)))
        for lane,kind in sorted(events,key=lambda e:e[1]):
            if kind=='start' and lane not in active:
                active.add(lane)
            elif kind=='end' and lane in active:
                active.remove(lane)
            else:
                raise ValueError('Ambiguous FFmpeg channel events. Check the recording.')
        last=t
    if active:
        raise ValueError('Unfinished channel event. Check the recording.')
    return result

def review(path, out, probe, media, save):
    data = probe(path)
    streams = data['streams']
    if (data['format']['format_name']!='wav' or len(streams)!=1 or
            streams[0].get('codec_type')!='audio' or streams[0].get('channels')!=2):
        raise ValueError('Channel review requires a single stereo WAV. For mono omit --channels.')
    log = media(path,'-vn','-af','silencedetect=n=-40dB:d=0.5:mono=1')
    spans = merge_events(log)
    note = (f'{len(spans)} regions. Each side is measured at -40 dB for at least 0.5 s. '
            'Regions split when the other side changes. Audition before editing.')
    save(out,spans or [dict(status='OK',channels='No long quiet events',start_s='',end_s='',duration_s='')],note)
    text = ''.join(f"{r['start_s']:.6f}\t{r['end_s']:.6f}\t{r['channels']}\n" for r in spans)
    (out/'labels.txt').write_text(text,encoding='utf8')
