"""Marca Inmobiliaria SS — guía: negro #111111, verde lima #D1FE17, blanco. Lora + Montserrat."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
BLACK=(17,17,17); LIME=(209,254,23); WHITE=(255,255,255)
MONT="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
LORA="/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
def mont(size,w=500):
    f=ImageFont.truetype(MONT,size); f.set_variation_by_axes([w]); return f
def lora(size,w=400):
    f=ImageFont.truetype(LORA,size); f.set_variation_by_axes([w]); return f

def spaced_width(d,text,font,sp):
    return sum(d.textlength(c,font=font) for c in text)+sp*(len(text)-1)
def spaced(d,cx,y,text,font,fill,sp):
    x=cx-spaced_width(d,text,font,sp)/2
    for c in text:
        d.text((x,y),c,font=font,fill=fill); x+=d.textlength(c,font=font)+sp

def draw_logo(im,cx,top,c_main,c_text,k=1.0,small=False,ss=2):
    """Dibuja el logo (techo, SS, línea, INMOBILIARIA). k escala; ss = supersampling del lienzo ya aplicado."""
    d=ImageDraw.Draw(im); s=ss*k
    roof_w,roof_h=520*s,180*s
    stroke=int((18 if small else 8)*s)
    y=top*ss
    A=(cx*ss,y+stroke/2)
    L=(cx*ss-roof_w/2,y+roof_h);R=(cx*ss+roof_w/2,y+roof_h)
    d.line([L,A,R],fill=c_main,width=stroke,joint="curve")
    r=stroke/2
    for p in (L,A,R): d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=c_main)
    # SS
    fs=lora(int(290*s),700 if small else 400)
    bb=d.textbbox((0,0),"SS",font=fs)
    ss_top=y+roof_h+28*s
    d.text((cx*ss-(bb[0]+bb[2])/2,ss_top-bb[1]),"SS",font=fs,fill=c_main)
    ss_bottom=ss_top+(bb[3]-bb[1])
    # línea
    ly=ss_bottom+38*s
    lw=int((8 if small else 3)*s)
    d.line([(cx*ss-140*s,ly),(cx*ss+140*s,ly)],fill=c_main,width=lw)
    # INMOBILIARIA
    ft=mont(int(74*s),800 if small else 500)
    bb2=d.textbbox((0,0),"I",font=ft)
    ty=ly+34*s-bb2[1]
    spaced(d,cx*ss,ty,"INMOBILIARIA",ft,c_text,17*s)
    return (ty+(bb2[3]))/ss

def logo_canvas(bg,c_main,c_text,size=1080,k=1.0,small=False):
    ss=2
    im=Image.new("RGB",(size*ss,size*ss),bg)
    # estimar alto total para centrar: dibujar de prueba
    tmp=Image.new("RGB",(size*ss,size*ss),bg)
    bottom=draw_logo(tmp,size/2,0,c_main,c_text,k,small,ss)
    top=(size-bottom)/2
    bottom=draw_logo(im,size/2,top,c_main,c_text,k,small,ss)
    return im.resize((size,size),Image.LANCZOS)
if __name__=="__main__":
    logo_canvas(BLACK,LIME,WHITE).save("logo_principal.png")
    logo_canvas(LIME,BLACK,BLACK).save("logo_sobre_verde.png")
    logo_canvas(BLACK,LIME,WHITE,k=1.1,small=True).save("perfil_logo.jpg",quality=95)
