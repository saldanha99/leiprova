import sys, pypdfium2 as p
from PIL import Image
pdf=p.PdfDocument(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]
ims=[pdf[i].render(scale=0.9).to_pil() for i in range(a-1,min(b,len(pdf)))]
w,h=ims[0].size; n=len(ims); cols=min(4,n); rows=(n+cols-1)//cols
sheet=Image.new("RGB",(w*cols,h*rows),"white")
for i,im in enumerate(ims): sheet.paste(im,((i%cols)*w,(i//cols)*h))
sheet.save(out)
