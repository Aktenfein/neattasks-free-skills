from pathlib import Path
import subprocess,sys,shutil,csv
d=Path(sys.argv[1])
d.mkdir(parents=True)
def write(name,s): (d/name).write_text(s,encoding='utf8')

write('chapters.txt','00:00 Intro\n00:08 First cut\n00:35 Export\n')
