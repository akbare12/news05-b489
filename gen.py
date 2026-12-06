#!/usr/bin/env python3
"""Render entry.png: Saturday 5 December 2026, 31 stories, 13 pictured.
Family B layout: teal masthead, KPI strip, 3 heroes, 10 cards, map+ALSO rail."""
from PIL import Image, ImageDraw, ImageFont
import math, os, textwrap
W=H=1024
INK=(24,28,32); PAPER=(247,243,233); TEAL=(10,52,61); TEAL2=(15,84,94)
RED=(178,34,34); GOLD=(214,164,52); CREAM=(255,251,238); MUT=(92,96,96)
SER="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SER2="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SAN="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SAN2="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
OBL="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
def F(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img,"RGBA")
def rr(x,y,a,b,r,fill,line=None,w=1): d.rounded_rectangle([x,y,a,b],r,fill=fill,outline=line,width=w)
def tx(x,y,s,f,c=INK,anchor=None): d.text((x,y),s,font=f,fill=c,anchor=anchor)
def wrap(s,f,mw):
    words=s.split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f)<=mw: cur=t
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    return lines
def block(x,y,s,f,mw,c=INK,lh=None,maxn=9):
    lh=lh or int(f.size*1.18)
    for ln in wrap(s,f,mw)[:maxn]: tx(x,y,ln,f,c); y+=lh
    return y
def pill(x,y,s,bg):
    f=F(SAN,8); w=d.textlength(s,font=f)+12
    rr(x,y,x+w,y+15,7,bg); tx(x+w/2,y+7,s,f,(255,255,255),"mm"); return x+w+5
def num(x,y,n,bg=RED,r=13):
    d.ellipse([x-r,y-r,x+r,y+r],fill=bg,outline=(255,255,255),width=2)
    tx(x,y,str(n),F(SAN,12 if n<10 else 10),(255,255,255),"mm")
# ---- masthead: deep teal, date right ----
d.rectangle([0,0,W,90],fill=TEAL)
for i in range(0,W,64): d.line([i,90,i+34,0],fill=(255,255,255,14),width=9)
tx(18,10,"THE DAY IN FULL",F(SER,34),CREAM)
tx(20,52,"31 STORIES  •  13 PICTURED  •  EVERY CLAIM LABELLED",F(SAN,10),GOLD)
tx(1006,12,"Saturday",F(SER,30),CREAM,"ra")
tx(1006,48,"5 December 2026",F(SER,25),GOLD,"ra")
d.rectangle([0,90,W,112],fill=RED)
tx(512,101,"KYIV BARRAGE  •  GAMBIA VOTES  •  FORT HOOD 1PM CST  •  HORMUZ F-16  •  BITCOIN BELOW $50K",F(SAN,11),(255,255,255),"mm")
# ---- KPI strip ----
kpis=[("1.15M","Gambia voters"),("4","killed Kyiv/Kaniv"),("123","drones overnight"),("26","Fujian tunnel dead"),
      ("5 + ~30","Reko Diq dead/hostages"),("1961","last US military execution"),("3rd","night over Riyadh")]
x=14
for i,(v,l) in enumerate(kpis):
    w=138 if i<6 else 142
    rr(x,118,x+w,154,6,CREAM,(190,180,150))
    tx(x+w/2,121,v,F(SAN,17),TEAL,"ma"); tx(x+w/2,141,l,F(SAN2,8),MUT,"ma"); x+=w+5
# ---- simple scene painter ----
def scene(x,y,w,h,kind,sky):
    global d
    base=img.copy(); d=ImageDraw.Draw(img,"RGBA")
    d.rectangle([x,y,x+w,y+h],fill=sky)
    # sun / moon disc offset varies by kind length (geometry variety)
    cx=x+w-24-(len(kind)*7)%36; r=min(13,max(7,h//6)); d.ellipse([cx-r,y+6,cx+r,y+6+2*r],fill=(246,205,92,220))
    gy=y+h-18; d.rectangle([x,gy,x+w,y+h],fill=(38,58,52))
    if kind in("city","power","sarov"):
        for i,bw in enumerate([26,36,22,42,30,24]):
            bx=x+8+i*(w-16)//6; bh=34+((i*29)%58)
            d.rectangle([bx,gy-bh,bx+bw,gy],fill=(28,38,52))
            for r in range(3):
                for c in range(2):
                    if (i+r+c)%2==0: d.rectangle([bx+5+c*11,gy-bh+7+r*13,bx+11+c*11,gy-bh+13+r*13],fill=(250,214,110))
        if kind=="city":
            for i in range(7):
                px=x+18+i*(w-36)//6; py=y+16+(i%3)*11
                d.line([px-7,py,px+7,py],fill=(240,240,240),width=2); d.line([px,py-5,px,py+5],fill=(240,240,240),width=2)
                d.ellipse([px-2,py-2,px+2,py+2],fill=RED)
        if kind=="power":
            d.polygon([(x+w//2,y+8),(x+w//2-13,y+48),(x+w//2-2,y+48),(x+w//2-12,y+h-24),(x+w//2+15,y+40),(x+w//2+3,y+40)],fill=GOLD)
        if kind=="sarov":
            for r,col in[(30,(240,140,50)),(20,(250,190,70)),(11,(255,240,180))]:
                d.ellipse([x+w//2-r,gy-46-r,x+w//2+r,gy-46+r],fill=col)
    elif kind in("ballot","forum","court"):
        for i in range(5):
            cx2=x+22+i*(w-44)//4; d.rectangle([cx2-5,y+34,cx2+5,gy],fill=CREAM)
        d.polygon([(x+6,y+34),(x+w//2,y+8),(x+w-6,y+34)],fill=(120,44,36))
        d.rectangle([x+8,gy-6,x+w-8,gy],fill=(90,80,66))
        if kind=="ballot":
            for i,c in enumerate([(200,50,50),(50,110,200),(240,190,60),(70,170,90)]):
                px=x+30+i*34; d.ellipse([px,gy-26,px+17,gy-9],fill=c,outline=(255,255,255),width=2)
        if kind=="court":
            d.ellipse([x+w//2-17,y+40,x+w//2+17,y+74],fill=CREAM,outline=INK,width=3)
            d.line([x+w//2,y+57,x+w//2,y+46],fill=INK,width=3); d.line([x+w//2,y+57,x+w//2+9,y+57],fill=RED,width=3)
    elif kind in("plane","missile"):
        d.polygon([(x+14,y+h-34),(x+w-18,y+22),(x+w-34,y+18),(x+34,y+h-44)],fill=(235,238,240))
        d.polygon([(x+w//2,y+h//2),(x+w//2-8,y+h-16),(x+w//2+22,y+h//2+8)],fill=RED)
        for i in range(4): d.line([x+10,y+h-20-i*9,x+44,y+h-30-i*9],fill=(255,255,255,170),width=3)
    elif kind=="tunnel":
        d.rectangle([x+8,y+14,x+w-8,gy],fill=(96,92,88))
        d.pieslice([x+w//2-34,y+16,x+w//2+34,gy+26],180,360,fill=(18,18,20))
        d.rectangle([x+w//2-34,min(y+40,gy),x+w//2+34,gy],fill=(18,18,20))
        for r,col in[(17,(240,130,40)),(10,(255,205,80))]:
            d.ellipse([x+w//2-r,gy-30-r,x+w//2+r,gy-30+r],fill=col)
    elif kind=="mine":
        d.polygon([(x+6,gy),(x+w//3,y+18),(x+w//2,gy)],fill=(122,92,62))
        d.polygon([(x+w//3,gy),(x+2*w//3,y+10),(x+w-6,gy)],fill=(96,72,50))
        d.rectangle([x+w//2-16,gy-38,x+w//2+16,gy],fill=(24,20,18))
        d.line([x+w//2-24,gy-38,x+w//2+24,gy-38],fill=GOLD,width=5)
    elif kind=="coin":
        cr=min(34,h//2-4); d.ellipse([x+w//2-cr,y+8,x+w//2+cr,y+8+2*cr],fill=GOLD,outline=(160,110,20),width=4)
        tx(x+w//2,y+8+cr,"B",F(SAN,int(cr*1.2)),(120,80,10),"mm")
        pts=[(x+10,y+h-26),(x+w//3,y+h-40),(x+w//2,y+h-24),(x+2*w//3,y+h-52),(x+w-12,y+h-70)]
        d.line(pts,fill=RED,width=4)
    elif kind in("ship","dam"):
        d.rectangle([x,gy-16,x+w,y+h],fill=(36,96,128))
        if kind=="ship":
            d.polygon([(x+14,gy-18),(x+w-14,gy-18),(x+w-30,gy+2),(x+30,gy+2)],fill=(52,58,66))
            d.rectangle([x+w//2-26,gy-40,x+w//2+26,gy-18],fill=(210,90,40))
            d.line([x+w//2,gy-40,x+w//2,gy-66],fill=CREAM,width=4)
        else:
            d.rectangle([x+16,y+26,x+w-16,gy-12],fill=(150,152,150))
            for i in range(4): d.line([x+30+i*(w-60)//3,gy-12,x+24+i*(w-60)//3,y+h-4],fill=(170,220,245),width=6)
    else:
        d.ellipse([x+w//2-30,y+16,x+w//2+30,y+76],fill=CREAM,outline=TEAL,width=4)
        tx(x+w//2,y+46,"?",F(SAN,36),TEAL,"mm")
    # clip: restore everything outside the scene rect, keep inside
    keep=img.crop((x,y,x+w,y+h)); img.paste(base,(0,0)); img.paste(keep,(x,y))
    d=ImageDraw.Draw(img,"RGBA")
# ---- heroes (left, order scrambled: Kyiv, Gambia, Fort Hood) ----
heroes=[
 (1,"city",(26,42,74),"UKRAINE • WAR","Russian barrage hits Kyiv and Kaniv overnight",
  "123 drones and 25 cruise missiles were launched; 4 people were killed. Ukraine faces all-day power cuts after grid strikes.",
  "WHY: scale of the overnight strike, and a grid under renewed pressure.","CONFIRMED","wire reports"),
 (2,"ballot",(86,150,170),"GAMBIA • ELECTION","Gambia votes as Barrow seeks a third term",
  "1.15M voters cast ballots with marbles; 7 candidates are in the race. The marble vote is the day's defining image.",
  "WHY: a third-term test decided by one of the world's most distinctive ballots.","CONFIRMED","wire reports"),
 (3,"court",(150,132,96),"UNITED STATES • JUSTICE","Fort Hood: Hasan firing squad set for 1pm CST",
  "SCHEDULED today: the first US military execution since 1961. Hasan killed 13 people in 2009. Not yet carried out at press time.",
  "WHY: a 65-year first, scheduled — not a completed execution.","SCHEDULED","official schedule"),
]
y=160
for n,kind,sky,kick,title,body,why,label,src in heroes:
    rr(14,y,628,y+152,8,CREAM,(196,186,158))
    scene(20,y+6,196,140,kind,sky); num(34,y+20,n)
    tx(228,y+8,kick,F(SAN,9),RED)
    yy=block(228,y+22,title,F(SER,20),388,INK,23,2)
    yy=block(228,yy+2,body,F(SAN2,11),388,(52,56,58),14,4)
    yy=block(228,yy+2,why,F(OBL,10),388,TEAL2,13,2)
    pill(228,y+130,label,RED if label!="SCHEDULED" else (146,102,16)); tx(300,y+132,src,F(SAN2,9),MUT)
    y+=158
# ---- 10 pictured cards, 5 x 2 ----
cards=[
 (4,"plane",(70,130,180),"HORMUZ • DEFENCE","US F-16 down near Hormuz","Pilot ejected off Oman; drone-boat rescue.","CLAIM"),
 (5,"tunnel",(70,70,80),"CHINA • DISASTER","Fujian tunnel truck fire kills 26","Truck fire in tunnel; 26 dead.","CONFIRMED"),
 (6,"mine",(170,140,90),"PAKISTAN • SECURITY","Reko Diq mine attack","5 killed; ~24-30 hostages; 950+ secured.","REPORTED"),
 (7,"missile",(40,50,90),"SAUDI • DEFENCE","Missile downed over Riyadh","Houthi missile intercepted; 3rd night.","REPORTED"),
 (8,"coin",(240,225,190),"MARKETS • CRYPTO","Bitcoin below $50k","~$41-45k intraday; encryption fears.","REPORTED"),
 (9,"power",(30,40,70),"UKRAINE • ENERGY","All-day power cuts","Grid strikes force all-day cuts.","CONFIRMED"),
 (10,"forum",(120,160,190),"QATAR • DIPLOMACY","Doha Forum opens","Iran/US stalemate; Araghchi attending.","REPORTED"),
 (11,"ship",(90,150,190),"UAE • SHIPPING","Tankers hit off Fujairah","Tankers hit / on fire near Hormuz.","REPORTED"),
 (12,"sarov",(90,80,110),"RUSSIA • INCIDENT","Sarov explosion, 5 dead","Radiation reported normal.","REPORTED"),
 (13,"dam",(110,160,180),"UKRAINE • INFRA","Kaniv dam hit, traffic closed","Dam strike reported; crossing closed.","CLAIM"),
]
for i,(n,kind,sky,kick,title,body,label) in enumerate(cards):
    cx=14+(i%5)*124; cy=638+(i//5)*148
    rr(cx,cy,cx+118,cy+142,7,CREAM,(196,186,158))
    scene(cx+5,cy+5,108,58,kind,sky); num(cx+17,cy+17,n,r=11)
    tx(cx+7,cy+65,kick,F(SAN,7),RED)
    block(cx+7,cy+74,title,F(SAN,10),105,INK,12,2)
    block(cx+7,cy+100,body,F(SAN2,9),105,(60,64,66),11,2)
    pill(cx+7,cy+125,label,TEAL2 if label=="CONFIRMED" else (146,102,16) if label=="CLAIM" else (90,90,120))
# ---- right: world map with numbered pins ----
rr(640,160,1010,368,8,(18,54,78))
tx(652,166,"WHERE IT HAPPENED — pins match story numbers",F(SAN,10),GOLD)
mx,my,mw,mh=648,188,354,168
d.rectangle([mx,my,mx+mw,my+mh],fill=(24,74,104))
land=(196,205,170)
# crude continents (lon/lat -> xy)
def P(lon,lat): return (mx+(lon+180)/360*mw, my+(82-lat)/140*mh)
def poly(pts): d.polygon([P(a,b) for a,b in pts],fill=land)
poly([(-168,66),(-140,70),(-110,68),(-85,66),(-65,50),(-70,42),(-80,32),(-90,20),(-105,20),(-122,38),(-130,55)])
poly([(-80,10),(-60,8),(-50,-5),(-58,-22),(-70,-40),(-75,-52),(-78,-30),(-80,-5)])
poly([(-18,15),(-10,32),(10,37),(32,31),(42,12),(50,12),(40,-8),(32,-28),(18,-34),(12,-18),(8,4)])
poly([(-10,44),(0,50),(18,56),(30,60),(45,68),(90,72),(140,72),(178,66),(160,55),(140,40),(122,30),(108,12),(100,6),(92,16),(80,8),(72,20),(58,26),(44,29),(34,36),(18,40),(0,38)])
poly([(112,-12),(136,-12),(150,-22),(146,-38),(128,-34),(114,-28)])
for lon,lat,n in [(30,50,1),(-15,13,2),(-97,31,3),(56,26,4),(118,26,5),(62,29,6),(47,25,7),(0,-38,8),(32,49,9),(51,25,10),(56,25,11),(43,55,12),(31,50,13)]:
    px,py=P(lon,lat)
    if n in(9,13): px+=11; py+=9
    if n==11: px+=10; py+=8
    if n==10: px-=11; py+=8
    d.ellipse([px-8,py-8,px+8,py+8],fill=RED,outline=(255,255,255),width=1)
    tx(px,py,str(n),F(SAN,8),(255,255,255),"mm")
tx(652,340,"8 = global markets.  4/10/11 cluster at Hormuz.  1/9/13 in Ukraine.",F(SAN2,9),(220,232,238))
# ---- ALSO: dark panel, 14-31 ----
rr(640,376,1010,928,8,(26,30,36))
tx(652,382,"ALSO TODAY",F(SER,17),GOLD); tx(1000,386,"14-31",F(SAN,10),(190,198,205),"ra")
also=[
 (14,"Waltz named White House press secretary","REPORTED"),(15,"Hezbollah: Qassem launches protest campaign","REPORTED"),
 (16,"China-linked hackers: Artex claim; China denies","CLAIM"),(17,"Farasan pier hit, limited damage reported","REPORTED"),
 (18,"Drone boat rescued the ejected F-16 pilot","REPORTED"),(19,"Marble voting: how Gambia casts its ballots","CONFIRMED"),
 (20,"Seven candidates chase Barrow's third term","CONFIRMED"),(21,"123 drones + 25 cruise missiles in one night","CONFIRMED"),
 (22,"950+ people secured at Reko Diq after attack","REPORTED"),(23,"Foreigners among ~24-30 Reko Diq hostages","REPORTED"),
 (24,"Quantum/AI encryption fears stalk Bitcoin","REPORTED"),(25,"Araghchi at Doha as Iran/US stalemate holds","REPORTED"),
 (26,"Sarov radiation readings reported normal","REPORTED"),(27,"Qassem protest campaign: what is being demanded","REPORTED"),
 (28,"Artex hack claim disputed; Beijing denial stands","CLAIM"),(29,"Bolton: 6 months prison — 4 Dec final","CONFIRMED"),
 (30,"US jobs -6,000 in November — 4 Dec final","CONFIRMED"),(31,"Tunisia migrants: 23 dead — 4 Dec final","CONFIRMED"),
]
yy=406
for n,t,lab in also:
    num(662,yy+7,n,bg=(70,80,92),r=10)
    tx(678,yy,t,F(SAN2,10.5) if False else F(SAN2,10),CREAM)
    tx(1000,yy+1,lab,F(SAN,7),GOLD if lab!="CLAIM" else (245,170,120),"ra")
    yy+=25
d.line([652,yy+2,1000,yy+2],fill=(90,100,110),width=1)
tx(652,yy+8,"DATE CHECK: Bolton / US jobs / Tunisia are 4 Dec finals,",F(SAN,9.5) if False else F(SAN,9),(255,214,140))
tx(652,yy+22,"left out of leads. Hormuz cause + Kaniv dam = CLAIM.",F(SAN,9),(255,214,140))
# ---- footer legend ----
rr(14,936,1010,1010,8,TEAL)
tx(26,944,"HOW TO READ THIS PAGE",F(SAN,11),GOLD)
block(26,962,"CONFIRMED = established fact.  REPORTED = reported, not yet confirmed.  CLAIM = one side's claim, disputed.  SCHEDULED = set to happen, not yet done.  Numbers match map pins.  Sources: wire and official reports, cross-checked 5 Dec.",F(SAN2,10),700,CREAM,13,3)
tx(1000,946,"1024 × 1024",F(SAN,10),CREAM,"ra"); tx(1000,964,"Sat 5 Dec 2026",F(SER,13),GOLD,"ra")
tx(1000,986,"31 stories • 13 pictured",F(SAN2,9),CREAM,"ra")
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print("wrote",out,img.size)
