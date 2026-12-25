"""Synthetic stereo line check. Safe to run in a fresh directory."""
from pathlib import Path
import math, struct, sys, wave

dst = Path(sys.argv[1])
dst.mkdir(parents=True)
rate = 16000
with wave.open(str(dst / 'episode.wav'), 'wb') as w:
    w.setparams((2, 2, rate, 0, 'NONE', 'NONE'))
    for i in range(5):
        buf = bytearray()
        for n in range(rate):
            sample = round(8000*math.sin(2*math.pi*400*(n+0.5)/rate))
            buf.extend(struct.pack('<hh', 0 if i in (1,2) else sample,
                                   0 if i in (2,3) else sample))
        w.writeframes(buf)
