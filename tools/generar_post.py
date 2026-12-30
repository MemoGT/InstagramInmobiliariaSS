#!/usr/bin/env python3
"""Generador de posts Inmobiliaria SS — guía de marca (negro #111111, verde lima #D1FE17, blanco).
Uso: python3 generar_post.py spec.json   (o importar generar(spec))
spec: {foto?, etiqueta, titulo (con **palabra clave** en verde), items?[], texto?, boton?, cierre?, salida}
Lienzo 1080x1350. Márgenes >=10%. Texto blanco sobre negro; negro sobre verde; nunca blanco sobre verde.
"""
import json, sys, re
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
from marca import *
W,H=1080,1350; M=108

def rich(d,text,font,y,base,key=LIME,x=M,maxw=W-2*M,gap=1.22):
    """Dibuja texto con **clave** en verde, con ajuste de línea; la puntuación pegada a la palabra clave se mantiene unida."""
    chars=[]
    for i,part in enumerate(re.split(r"\*\*",text)):
        for ch in part: chars.append((ch,key if i%2 else base))
    words=[];cur=[]
    for ch,c in chars:
        if ch.isspace():
            if cur: words.append(cur);cur=[]
        else: cur.append((ch,c))
    if cur: words.append(cur)
    sp=d.textlength(" ",font=font)
    def wlen(w): return d.textlength("".join(c for c,_ in w),font=font)
    lines=[];cl=[];cw=0
    for w in words:
        ww=wlen(w)
        if cl and cw+sp+ww>maxw: lines.append(cl);cl=[];cw=0
        cw+=(sp if cl else 0)+ww;cl.append(w)
    lines.append(cl)
    for ln in lines:
        xx=x
        for w in ln:
            for ch,c in w:
                d.text((xx,y),ch,font=font,fill=c); xx+=d.textlength(ch,font=font)
            xx+=sp
        y+=int(font.size*gap)
    return y

def fondo(foto,oscuro=0.80):
    base=Image.new("RGB",(W,H),BLACK)
    if not foto: return base
    ph=Image.open(foto).convert("RGB")
    s=W/ph.width; ph=ph.resize((W,int(ph.height*s)))
    if ph.height>=H:
        t=(ph.height-H)//2; ph=ph.crop((0,t,W,t+H))
    else: ph=ph.resize((W,H))
    ph=ImageOps.grayscale(ph.filter(ImageFilter.GaussianBlur(7))).convert("RGB")
    return Image.blend(ph,base,oscuro)

def etiqueta(im,txt,x=M,y=112):
    d=ImageDraw.Draw(im,"RGBA"); f=mont(26,500)
    w=spaced_width(d,txt,f,5)
    d.rounded_rectangle([x,y,x+w+56,y+64],radius=18,fill=(17,17,17,230),outline=LIME,width=2)
    spaced(d,x+28+w/2,y+16,txt,f,LIME,5)

def pie(im):
    d=ImageDraw.Draw(im)
    d.line([(M,H-190),(W-M,H-190)],fill=LIME,width=2)
    spaced(d,M+spaced_width(d,"INMOBILIARIA",mont(24,500),7)/2,H-152,"INMOBILIARIA",mont(24,500),WHITE,7)
    num=mont(34,800); lab=mont(24,500)
    nw=d.textlength("3287-5430",font=num); d.text((W-M-nw,H-158),"3287-5430",font=num,fill=LIME)
    d.text((W-M-nw-16-d.textlength("WhatsApp",font=lab),H-150),"WhatsApp",font=lab,fill=WHITE)

def generar(spec):
    im=fondo(spec.get("foto"),spec.get("oscuro",0.80)); d=ImageDraw.Draw(im)
    etiqueta(im,spec["etiqueta"]); d=ImageDraw.Draw(im)
    items=spec.get("items")
    y=rich(d,spec["titulo"],mont(64 if items else 72,800),270,WHITE)
    if items:
        y+=56
        for i,t in enumerate(items,1):
            d.ellipse([M,y,M+76,y+76],outline=LIME,width=3)
            d.text((M+38,y+40),str(i),font=mont(34,800),fill=LIME,anchor="mm")
            yy=rich(d,t,mont(36,500),y+10,WHITE,x=M+112,maxw=W-2*M-112,gap=1.3)
            y=max(y+104,yy+24)
        if spec.get("cierre"): rich(d,spec["cierre"],mont(34,500),y+18,WHITE)
    else:
        d.line([(M,y+26),(M+120,y+26)],fill=LIME,width=3)
        if spec.get("texto"): y=rich(d,spec["texto"],mont(36,500),y+70,WHITE,gap=1.4)
        if spec.get("boton"):
            d.rounded_rectangle([M,y+56,W-M,y+176],radius=18,fill=LIME)
            d.text((W//2,y+116),spec["boton"],font=mont(38,800),fill=BLACK,anchor="mm")
    pie(im); im.save(spec.get("salida","post.jpg"),quality=95)
if __name__=="__main__": generar(json.load(open(sys.argv[1],encoding="utf-8")))
