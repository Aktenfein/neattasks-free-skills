from pathlib import Path
import subprocess,sys,shutil,csv
d=Path(sys.argv[1])
d.mkdir(parents=True)
def write(name,s): (d/name).write_text(s,encoding='utf8')

write('links.csv','url\nhttps://example.org/a?utm_source=feed&utm_medium=social&utm_campaign=launch\nhttps://example.org/b?utm_source=Feed&utm_medium=organic\n')
