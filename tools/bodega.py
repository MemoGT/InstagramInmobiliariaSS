import sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from marca import *
import generar_post as G
W=1080; M=108
def S(n): return Image.open(f"src/{n}_c.png")
def bg(H,foto=None,osc=0.8):
    base=Image.new("RGB",(W,H),BLACK)
    if not foto: return base
    ph=foto.copy(); s=max(W/ph.width,H/ph.height); ph=ph.resize((int(ph.width*s)+1,int(ph.height*s)+1))
    l=(ph.width-W)//2;t=(ph.height-H)//2; ph=ph.crop((l,t,l+W,t+H)).filter(ImageFilter.GaussianBlur(14))
    return Image.blend(ImageOps.grayscale(ph).convert("RGB"),base,osc)
def photo(im,foto,x,y,w,h=None,maxh=None):
    p=foto.copy(); s=w/p.width; p=p.resize((w,int(p.height*s)),Image.LANCZOS)
    if maxh and p.height>maxh:
        t=(p.height-maxh)//2; p=p.crop((0,t,w,t+maxh))
    im.paste(p,(x,y)); ImageDraw.Draw(im).rectangle([x,y,x+w-1,y+p.height-1],outline=LIME,width=2); return y+p.height
def pie(im,H,y=None):
    d=ImageDraw.Draw(im); y=y or H-190
    d.line([(M,y),(W-M,y)],fill=LIME,width=2)
    f=mont(24,500); spaced(d,M+spaced_width(d,"INMOBILIARIA",f,7)/2,y+38,"INMOBILIARIA",f,WHITE,7)
    num=mont(34,800); lab=mont(24,500); nw=d.textlength("3287-5430",font=num)
    d.text((W-M-nw,y+32),"3287-5430",font=num,fill=LIME); d.text((W-M-nw-16-d.textlength("WhatsApp",font=lab),y+40),"WhatsApp",font=lab,fill=WHITE)
def etq(im,t,y=112): G.etiqueta(im,t,y=y)
def items(d,y,lst,size=34):
    for i,t in enumerate(lst,1):
        d.ellipse([M,y,M+68,y+68],outline=LIME,width=3); d.text((M+34,y+36),str(i),font=mont(30,800),fill=LIME,anchor="mm")
        yy=G.rich(d,t,mont(size,500),y+8,WHITE,x=M+100,maxw=W-2*M-100,gap=1.28); y=max(y+92,yy+22)
    return y
def price(im,d,y,txt="Q11,500,000"):
    f=mont(64,800); w=d.textlength(txt,font=f)
    d.rounded_rectangle([M,y,M+w+64,y+104],radius=18,fill=LIME); d.text((M+32,y+52),txt,font=f,fill=BLACK,anchor="lm"); return y+104
def car():
    out=[]
    # 1
    im=bg(1350,S("nave")); etq(im,"BODEGA EN VENTA"); d=ImageDraw.Draw(im)
    d.text((W-M,144),"Desliza →",font=mont(26,500),fill=WHITE,anchor="rm")
    y=photo(im,S("nave"),M,230,W-2*M)+48; d=ImageDraw.Draw(im)
    y=G.rich(d,"San Cristóbal, **zona 8** de Mixco",mont(56,800),y,WHITE)
    d.text((M,y+4),"2,610 m² de terreno  ·  524 m² de nave industrial",font=mont(28,500),fill=WHITE)
    price(im,d,y+70); pie(im,1350); out.append(im)
    # 2
    im=bg(1350,S("entrada1")); etq(im,"LA NAVE"); d=ImageDraw.Draw(im)
    pw=(W-2*M-24)//2; y1=photo(im,S("entrada1"),M,230,pw,maxh=520); photo(im,S("fondo1"),M+pw+24,230,pw,maxh=520); d=ImageDraw.Draw(im)
    y=G.rich(d,"Una nave **amplia** y despejada",mont(54,800),y1+50,WHITE)+30
    for i,(a,b) in enumerate([("45 m","de fondo"),("8 m","altura al hombro"),("9.5 m","altura al centro")]):
        x=M+i*((W-2*M-40)//3+20); bw=(W-2*M-40)//3
        d.rounded_rectangle([x,y,x+bw,y+130],radius=18,outline=LIME,width=2)
        d.text((x+bw/2,y+46),a,font=mont(38,800),fill=LIME,anchor="mm"); d.text((x+bw/2,y+96),b,font=mont(21,500),fill=WHITE,anchor="mm")
    pie(im,1350); out.append(im)
    # 3
    im=bg(1350,S("nave")); etq(im,"ESTRUCTURA Y PISO"); y=photo(im,S("nave"),M,230,W-2*M,maxh=330)+44; d=ImageDraw.Draw(im)
    y=G.rich(d,"Hecha para **trabajo pesado**",mont(54,800),y,WHITE)+24
    items(d,y,["Piso de concreto hidráulico reforzado de **4,000 psi**, para tráfico pesado","**1,210 m²** de área de concreto","Muros de block con columnas de concreto reforzado y techo curvo de aluzinc","Ingresa **cabezal con rastra**"],30)
    pie(im,1350); out.append(im)
    # 4
    im=bg(1350,S("balcon")); etq(im,"MÓDULO DE OFICINAS"); y=photo(im,S("balcon"),M,230,W-2*M,maxh=340)+44; d=ImageDraw.Draw(im)
    y=G.rich(d,"Oficinas **nuevas**, en dos niveles",mont(52,800),y,WHITE)
    d.text((M,y+2),"327 m² de construcción",font=mont(28,500),fill=LIME); y+=62
    cw=(W-2*M-30)//2
    for x,tt,ls in [(M,"Nivel 1",["Salón de juegos con baño y balcón","Gradas al segundo nivel"]),(M+cw+30,"Nivel 2",["Recepción y sala de espera","Oficina principal con baño","2 oficinas secundarias","Sala de reuniones con balcón","Comedor de personal y baño general"])]:
        d.text((x,y),tt,font=mont(28,800),fill=LIME); yy=y+44
        for l in ls: yy=G.rich(d,"· "+l,mont(26,500),yy,WHITE,x=x,maxw=cw,gap=1.28)+8
    pie(im,1350); out.append(im)
    # 5
    im=bg(1350); etq(im,"EL TERRENO"); d=ImageDraw.Draw(im)
    d.text((M,262),"2,610.39 m²",font=mont(92,800),fill=LIME)
    d.text((M,388),"de terreno registrado",font=mont(36,800),fill=WHITE); d.text((M,442),"equivalen a 3,735.85 varas cuadradas",font=mont(28,500),fill=WHITE)
    items(d,540,["Muro perimetral","Muro de contención en la parte del fondo","Plataformas internas para parqueo de vehículos","La nave está retirada 50 cm del muro perimetral"],34)
    pie(im,1350); out.append(im)
    # 6
    im=bg(1350); etq(im,"ANTES DE DECIDIR"); d=ImageDraw.Draw(im)
    y=G.rich(d,"Lo que te recomendamos **verificar**",mont(64,800),270,WHITE)+50
    y=items(d,y,["**Uso de suelo** y licencias con la municipalidad, según tu actividad","**Documentos** del inmueble, con tu abogado","Una **visita** para ver la bodega en persona"],34)
    G.rich(d,"Te lo decimos con **claridad** desde el inicio.",mont(32,500),y+30,WHITE)
    pie(im,1350); out.append(im)
    # 7
    im=bg(1350,S("nave")); etq(im,"AGENDA TU VISITA"); y=photo(im,S("nave"),M,230,W-2*M)+50; d=ImageDraw.Draw(im)
    y=G.rich(d,"Bodega en San Cristóbal, **zona 8** de Mixco",mont(48,800),y,WHITE)+10
    y=price(im,d,y+10)
    d.rounded_rectangle([M,y+36,W-M,y+140],radius=18,outline=LIME,width=3); d.text((W//2,y+88),"Escríbenos por WhatsApp",font=mont(34,800),fill=LIME,anchor="mm")
    pie(im,1350); out.append(im)
    return out
def logo_small(k=0.5):
    return logo_canvas(BLACK,LIME,WHITE,size=1080,k=1.0)
def reelcard(n,foto,lines,sub=None,etiqueta=None):
    H=1920; im=bg(H,foto,0.82); d=ImageDraw.Draw(im)
    y=260
    if foto: y=photo(im,foto,M,250,W-2*M,maxh=760)+60
    d=ImageDraw.Draw(im)
    y=G.rich(d,lines,mont(70,800),y,WHITE)
    if sub: d.line([(M,y+16),(M+120,y+16)],fill=LIME,width=3); d.text((M,y+50),sub,font=mont(36,500),fill=WHITE)
    pie(im,H,y=1440+20); return im
def reel():
    L=[]
    L.append(reelcard(1,S("nave"),"¿Mueves carga con **rastra?**","Mira esta bodega"))
    L.append(reelcard(2,S("entrada1"),"San Cristóbal, **zona 8** de Mixco","2,610 m² de terreno"))
    L.append(reelcard(3,S("fondo1"),"**45 m** de fondo","9.5 m de altura al centro"))
    L.append(reelcard(4,S("nave"),"Piso reforzado. **Entra cabezal.**","Concreto de 4,000 psi"))
    L.append(reelcard(5,S("balcon"),"Oficinas **nuevas** en 2 niveles","327 m² · con balcón"))
    # cierre
    im=Image.new("RGB",(W,1920),BLACK); lg=logo_canvas(BLACK,LIME,WHITE,size=1080,k=0.8).resize((620,620)); im.paste(lg,((W-620)//2,230))
    d=ImageDraw.Draw(im); y=price(im,d,930); 
    d.text((M,y+50),"Bodega en San Cristóbal, zona 8",font=mont(36,500),fill=WHITE)
    d.text((M,y+110),"Escríbenos por WhatsApp",font=mont(36,500),fill=WHITE)
    d.text((M,y+170),"3287-5430",font=mont(72,800),fill=LIME)
    L.append(im); return L
def story():
    H=1920; im=bg(H,S("nave"),0.82); etq(im,"BODEGA EN VENTA",y=250); y=photo(im,S("nave"),M,380,W-2*M)+60; d=ImageDraw.Draw(im)
    y=G.rich(d,"San Cristóbal, **zona 8** de Mixco",mont(64,800),y,WHITE)
    d.text((M,y+6),"2,610 m² de terreno · 524 m² de nave",font=mont(30,500),fill=WHITE)
    y=price(im,d,y+70)
    d.rounded_rectangle([M,y+40,W-M,y+150],radius=18,outline=LIME,width=3); d.text((W//2,y+95),"Escríbenos por WhatsApp",font=mont(36,800),fill=LIME,anchor="mm")
    pie(im,H,y=1440+20); return im
if __name__=="__main__":
    import os; os.makedirs("bodega",exist_ok=True)
    for i,im in enumerate(car(),1): im.save(f"bodega/c{i}.jpg",quality=95)
    story().save("bodega/story.jpg",quality=95)
    for i,im in enumerate(reel(),1): im.save(f"bodega/r{i}.png")
