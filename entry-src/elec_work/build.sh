cd ${0:a:h}/..; C=${PWD:h}
python3 -c "
b=open('elec_work/body.html').read().replace('SCHEMATIC',open('elec_work/sch.svg').read()); open('entry/electrical.html','w').write(b)"
python3 $C/entry_pdf.py $C/entry-src/entry electrical:6
pdftoppm -r 60 -png entry/electrical.pdf elec_work/p
cd elec_work; python3 -c "
from PIL import Image,ImageDraw
import glob
ims=[Image.open(f) for f in sorted(glob.glob('p-*.png'))]
w,h=ims[0].size; c=Image.new('RGB',(w*3,h*2),'white')
for i,im in enumerate(ims): c.paste(im,((i%3)*w,(i//3)*h)); ImageDraw.Draw(c).rectangle([(i%3)*w,(i//3)*h,(i%3+1)*w-1,(i//3+1)*h-1],outline='gray')
c.save('sheet.png')"
