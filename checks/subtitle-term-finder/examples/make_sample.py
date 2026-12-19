from pathlib import Path
import subprocess,sys,shutil,csv
d=Path(sys.argv[1])
d.mkdir(parents=True)
def write(name,s): (d/name).write_text(s,encoding='utf8')

write('terms.txt','NeatTasks\nNeria\nSola\n')
write('clip.srt','1\n00:00:00,000 --> 00:00:03,000\nTry Neattasks and Neria.\n')
