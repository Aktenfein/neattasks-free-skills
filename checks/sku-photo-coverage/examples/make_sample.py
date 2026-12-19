from pathlib import Path
import subprocess,sys,shutil,csv
d=Path(sys.argv[1])
d.mkdir(parents=True)
def write(name,s): (d/name).write_text(s,encoding='utf8')

write('items.csv','sku,views\n043,front back\n044,front\n')
for n in ['043_front.png','044_front.png']:
    (d/n).write_bytes(__import__('base64').b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII='))
