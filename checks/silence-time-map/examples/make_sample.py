from pathlib import Path
import subprocess,sys,shutil,csv
d=Path(sys.argv[1])
d.mkdir(parents=True)
def write(name,s): (d/name).write_text(s,encoding='utf8')

subprocess.run(['ffmpeg','-loglevel','error','-n','-f','lavfi','-i','sine=frequency=350:duration=2','-af',"volume=0:enable='between(t,0.5,1.3)'",str(d/'episode.wav')],check=True)
