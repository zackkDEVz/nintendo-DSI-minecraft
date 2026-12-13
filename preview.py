from PIL import Image, ImageDraw, ImageFont
import math
W,H=352,456
C={"black":((30,30,36),(14,14,18),(78,78,92),(8,8,10),(232,232,240)),
   "blue":((40,96,196),(20,54,124),(120,168,240),(12,31,74),(232,240,255)),
   "white":((236,236,240),(186,190,200),(255,255,255),(138,143,160),(48,48,64))}
f=ImageFont.load_default()
def shell(name):
    body,shade,light,pad,txt=C[name]
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle([24,222,W-24,234],fill=shade)
    d.rounded_rectangle([0,0,W-1,226],18,fill=shade); d.rounded_rectangle([2,2,W-3,224],16,fill=body)
    d.rounded_rectangle([0,230,W-1,H-1],18,fill=shade); d.rounded_rectangle([2,232,W-3,H-3],16,fill=body)
    d.rectangle([14,3,W-14,4],fill=light)
    for y in (16,248): d.rounded_rectangle([40,y-8,W-40,y+200],6,fill=(8,8,10))
    d.ellipse([173,5,179,11],fill=(5,5,7))
    # top screen: home
    for y in range(192):
        t=y/191; d.line([(48,16+y),(303,16+y)],fill=(int(191+53*t),int(227+23*t),255))
    d.text((128+48-22,16+30),"21:30",fill=(42,74,122),font=f)
    d.rounded_rectangle([76,126,276,166],8,fill=(240,248,255)); d.text((176-20,140),"Câmera",fill=(26,42,74),font=f)
    # bottom screen: icons
    for y in range(192):
        t=y/191; d.line([(48,248+y),(303,248+y)],fill=(int(246-25*t),int(248-19*t),int(252-10*t)))
    cols=[(224,72,72),(63,165,90),(240,160,32),(74,123,208)]; names=["Câmera","Chat","Flipbook","Sobre"]
    for i,c in enumerate(cols):
        x=48+4+i*64; y=248+56
        if i==0: d.rounded_rectangle([x-3,y-3,x+59,y+59],9,fill=(47,128,237))
        d.rounded_rectangle([x,y,x+56,y+56],8,fill=c)
        d.rounded_rectangle([x+9,y+18,x+47,y+44],5,fill="white") if i==0 else d.ellipse([x+10,y+10,x+46,y+46],fill="white")
        d.text((x+28-len(names[i])*3,y+68),names[i],fill=(26,42,74),font=f)
    # controles
    d.rectangle([17,330,31,370],fill=pad); d.rectangle([4,343,44,357],fill=pad)
    for (cx,cy,l) in [(342,350,"A"),(328,364,"B"),(328,336,"X"),(314,350,"Y")]:
        d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=shade); d.ellipse([cx-7,cy-7,cx+7,cy+7],fill=pad); d.text((cx-3,cy-5),l,fill=(176,180,200) if name!="white" else "white",font=f)
    d.rounded_rectangle([6,234,46,244],4,fill=pad); d.rounded_rectangle([306,234,346,244],4,fill=pad)
    d.rounded_rectangle([200,442,230,452],4,fill=pad); d.rounded_rectangle([238,442,268,452],4,fill=pad)
    d.text((52,443),"videogame DS",fill=txt,font=f); d.ellipse([12,423,16,427],fill=(60,220,90))
    return im
bg=Image.new("RGB",(W*3+80,H+40),(70,110,70))
for i,n in enumerate(C): bg.paste(shell(n),(20+i*(W+20),20),shell(n))
bg=bg.resize((bg.width*3//4,bg.height*3//4),Image.LANCZOS); bg.save("/mnt/user-data/outputs/preview_menu_3_cores.png")
# texturas ampliadas
R="src/main/resources/assets/videogameds/textures/item/"
sheet=Image.new("RGB",(3*400,3*240),(40,40,40))
for r,n in enumerate(C):
    for c,p in enumerate(["shell","top","bot"]):
        im=Image.open(f"{R}{n}_{p}.png").crop((0,0,96,56)).resize((384,224),Image.NEAREST); sheet.paste(im,(c*400+8,r*240+8))
sheet.save("/mnt/user-data/outputs/preview_texturas.png")
