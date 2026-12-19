from pathlib import Path
import subprocess,sys,shutil,csv
d=Path(sys.argv[1])
d.mkdir(parents=True)
def write(name,s): (d/name).write_text(s,encoding='utf8')

write('screens.csv','screen,en,de,fr\n01,Start,Start,\n02,Open,Öffnen,Ouvrir\n')
