from pathlib import Path
import subprocess,sys,shutil,csv
d=Path(sys.argv[1])
d.mkdir(parents=True)
def write(name,s): (d/name).write_text(s,encoding='utf8')

import wave,struct
with wave.open(str(d/'loop.wav'),'wb') as f:
    f.setparams((2,2,44100,0,'NONE','not compressed'))
    f.writeframes(b''.join(struct.pack('<hh',i%1000,i//2) for i in range(44100)))
