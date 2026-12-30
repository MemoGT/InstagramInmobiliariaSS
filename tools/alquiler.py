import os
from PIL import Image, ImageOps
from bodega import *
U="/mnt/user-data/uploads/"
def L(n): return ImageOps.exif_transpose(Image.open(U+n)).convert("RGB")
fach=L("af1b509f-image.jpg"); sala=L("2ea237e6-image.jpg"); coc=L("10c75661-image.jpg"); ban=L("624f31a6-image.jpg")
for n,i in [("fach",fach),("sala",sala),("coc",coc),("ban",ban)]: print(n,i.size)
def slide(etiqueta,foto,titulo,its=None,foto2=None,maxh=560):
    im=bg(1350,foto,0.84); etq(im,etiqueta)
    if foto2:
        pw=(W-2*M-24)//2; y=photo(im,foto,M,230,pw,maxh=maxh); photo(im,foto2,M+pw+24,230,pw,maxh=maxh)
    else: y=photo(im,foto,M,230,W-2*M,maxh=maxh)
    d=ImageDraw.Draw(im); y=G.rich(d,titulo,mont(54,800),y+48,WHITE)+20
    if its: items(d,y,its,32)
    pie(im,1350); return im
out=[]
# 1 portada
im=bg(1350,fach,0.84); etq(im,"APARTAMENTO EN ALQUILER"); d=ImageDraw.Draw(im); d.text((W-M,144),"Desliza →",font=mont(26,500),fill=WHITE,anchor="rm")
y=photo(im,fach,M,230,W-2*M,maxh=560)+44; d=ImageDraw.Draw(im)
y=G.rich(d,"Apartamento **nuevo**, dentro de garita de seguridad",mont(50,800),y,WHITE)
price(im,d,y+14,"Q6,000 / alquiler") if False else None
f=mont(56,800); t="Alquiler Q6,000"; w=d.textlength(t,font=f)
d.rounded_rectangle([M,y+18,M+w+64,y+118],radius=18,fill=LIME); d.text((M+32,y+68),t,font=f,fill=BLACK,anchor="lm")
pie(im,1350); out.append(im)
out.append(slide("ESPACIOS",coc,"Sala, comedor y **cocina**",["**Sala**","**Comedor** y cocina","**Área social** amplia"],foto2=sala,maxh=520))
out.append(slide("HABITACIONES Y BAÑOS",ban,"Pensado para **vivir cómodo**",["**Habitación master** con walking closet y baño interno","**2 habitaciones** secundarias con closet","**Baño** secundario"],maxh=400))
# 4 servicios (sin foto)
im=bg(1350); etq(im,"INCLUYE"); d=ImageDraw.Draw(im)
y=G.rich(d,"Todo **a la mano**",mont(72,800),270,WHITE)+50
items(d,y,["**Lavandería** con pila","**Área de tendedero**","Dentro de **garita de seguridad**","**Apartamento nuevo**"],38)
pie(im,1350); out.append(im)
# 5 ubicación y cierre
im=bg(1350,sala,0.84); etq(im,"UBICACIÓN"); d=ImageDraw.Draw(im)
y=G.rich(d,"Garita frente a **Iglesia San Cayetano**",mont(58,800),270,WHITE)+20
d.line([(M,y+6),(M+120,y+6)],fill=LIME,width=3)
y=G.rich(d,"A 5 minutos de **Majadas** y **Naranjo**",mont(38,500),y+50,WHITE)+30
y=price(im,d,y+10,"Q6,000"); d=ImageDraw.Draw(im); d.text((M+d.textlength("Q6,000",font=mont(64,800))+64+24,y-52),"de alquiler",font=mont(34,500),fill=WHITE,anchor="lm")
d.rounded_rectangle([M,y+40,W-M,y+144],radius=18,outline=LIME,width=3); d.text((W//2,y+92),"Escríbenos por WhatsApp",font=mont(34,800),fill=LIME,anchor="mm")
pie(im,1350); out.append(im)
os.makedirs("alq",exist_ok=True)
for i,im in enumerate(out,1): im.save(f"alq/a{i}.jpg",quality=95)
m=Image.new("RGB",(5*432,540))
for i,im in enumerate(out): t=im.copy(); t.thumbnail((432,540)); m.paste(t,(i*432,0))
m.save("alq_montaje.jpg",quality=90)
