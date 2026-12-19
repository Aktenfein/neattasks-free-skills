from pathlib import Path
import subprocess,sys,shutil,csv
d=Path(sys.argv[1])
d.mkdir(parents=True)
def write(name,s): (d/name).write_text(s,encoding='utf8')

write('brands.txt','NeatTasks\nNeria\n')
write('queries.csv','query,clicks,impressions\nneattasks tools,15,200\nvideo editing,22,400\n')
