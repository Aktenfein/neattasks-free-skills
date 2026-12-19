from pathlib import Path
import subprocess,sys,shutil,csv
d=Path(sys.argv[1])
d.mkdir(parents=True)
def write(name,s): (d/name).write_text(s,encoding='utf8')

subprocess.run(['ffmpeg','-loglevel','error','-n','-f','lavfi','-i','sine=frequency=400:duration=3','-af','volume=-18dB',str(d/'voice.wav')],check=True)
