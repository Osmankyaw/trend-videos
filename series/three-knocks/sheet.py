"""Contact sheets: sheet.py DIR OUT ep..."""
import sys,glob
from PIL import Image
d,o,*e=sys.argv[1:];F=sum((sorted(glob.glob(f"{d}/{n}-*.jpg")) for n in e),[]);c=6;w,h=360,640
s=Image.new("RGB",(c*w,-(-len(F)//c)*h))
for i,f in enumerate(F):s.paste(Image.open(f).resize((w,h)),(i%c*w,i//c*h))
s.save(o)
