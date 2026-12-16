
from PIL import Image, ImageDraw, ImageFont
import os
OUT="/workspace/x-daily-posts/alt-2026-12-12"
G="/usr/share/fonts/truetype/sand-box/google/"
def font(name,size,w=None):
    p={"inter":G+"Inter/Inter-VariableFont_opsz,wght.ttf","space":G+"Space Grotesk/SpaceGrotesk-VariableFont_wght.ttf",
       "mono":G+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf","black":G+"Archivo Black/ArchivoBlack-Regular.ttf",
       "geist":G+"Geist/Geist-VariableFont_wght.ttf"}[name]
    f=ImageFont.truetype(p,size)
    if w:
        try: f.set_variation_by_name(w)
        except Exception as e: print(e)
    return f

CHECKS=["Swallowed errors","Hard-coded machine paths","Python fn >80 lines or >25 branches",
        "6-line block copied twice","Old debt baselined: flag only NEW breaks"]

def rrect(d,xy,r,fill=None,outline=None,width=1):
    d.rounded_rectangle(xy,radius=r,fill=fill,outline=outline,width=width)

def arrow(d,x1,x2,y,color,w=4,head=12):
    d.line([(x1,y),(x2-head+2,y)],fill=color,width=w)
    d.polygon([(x2,y),(x2-head,y-head*0.7),(x2-head,y+head*0.7)],fill=color)

def ctext(d,cx,cy,t,f,fill):
    d.text((cx,cy),t,font=f,fill=fill,anchor="mm")

# ---------- (a) system diagram, light ----------
def diagram():
    W,H=1200,675
    bg=(241,245,249); ink=(15,23,42); mut=(100,116,139); blue=(37,99,235); amber=(217,119,6); amberbg=(254,243,199)
    green=(5,150,105); line=(203,213,225); white=(255,255,255)
    im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im)
    # subtle grid dots
    for x in range(20,W,28):
        for y in range(20,H,28):
            d.ellipse([x-1,y-1,x+1,y+1],fill=(226,232,240))
    f_small=font("mono",20,"Medium"); f_title=font("space",44,"Bold")
    d.text((48,34),"AFTER EVERY CLAUDE CODE TURN",font=f_small,fill=blue)
    d.text((46,62),"End-of-turn checks, step by step",font=f_title,fill=ink)

    top=150; bot=560; cy=(top+bot)//2
    # node 1
    x=32; w1=180
    rrect(d,[x,cy-70,x+w1,cy+70],18,fill=ink)
    ctext(d,x+w1/2,cy-20,"Claude Code",font("space",28,"Bold"),white)
    ctext(d,x+w1/2,cy+18,"turn ends",font("space",28,"Bold"),(147,197,253))
    arrow(d,x+w1+6,x+w1+44,cy,mut,4,12)
    # node 2 checker
    x2=x+w1+48; w2=160
    rrect(d,[x2,cy-70,x2+w2,cy+70],18,fill=white,outline=blue,width=4)
    ctext(d,x2+w2/2,cy-22,"Checker",font("space",30,"Bold"),ink)
    ctext(d,x2+w2/2,cy+18,"runs 5 checks",font("inter",19,"Medium"),mut)
    # arrows fan to checks
    x3=x2+w2+52; w3=440
    arrow(d,x2+w2+6,x3-6,cy,mut,4,12)
    # checks panel
    rrect(d,[x3-12,top-6,x3+w3+12,bot+6],20,fill=white,outline=line,width=2)
    rowh=(bot-top)/5
    fi=font("inter",21,"SemiBold"); fw=font("mono",17,"Bold")
    for i,c in enumerate(CHECKS):
        y0=top+i*rowh+4; y1=top+(i+1)*rowh-4
        rrect(d,[x3,y0,x3+w3,y1],12,fill=(248,250,252))
        mid=(y0+y1)/2
        # number circle
        d.ellipse([x3+12,mid-16,x3+44,mid+16],fill=blue)
        ctext(d,x3+28,mid,str(i+1),font("space",19,"Bold"),white)
        d.text((x3+56,mid),c,font=fi,fill=ink,anchor="lm")
    # arrow to nudge
    x4=x3+w3+12
    arrow(d,x4+4,x4+36,cy,mut,4,12)
    x5=x4+40; w5=W-32-x5
    rrect(d,[x5,cy-90,x5+w5,cy+90],18,fill=amberbg,outline=amber,width=4)
    ctext(d,x5+w5/2,cy-44,"NUDGE",font("mono",22,"Bold"),amber)
    ctext(d,x5+w5/2,cy-6,"Warns,",font("space",28,"Bold"),ink)
    ctext(d,x5+w5/2,cy+28,"never blocks",font("space",28,"Bold"),ink)
    ctext(d,x5+w5/2,cy+64,"~0.06s/turn",font("mono",19,"Medium"),mut)
    # footer
    ff=font("inter",21,"Medium")
    d.text((48,600),"Tests: 107 run · 106 pass · 1 skip",font=ff,fill=mut)
    d.text((W-48,600),"Gap: Codex edits not covered yet",font=font("inter",21,"SemiBold"),fill=(190,40,60),anchor="ra")
    im.save(OUT+"/still-a-system-diagram.png")

# ---------- (b) bold minimal ----------
def bold():
    W,H=1200,675
    bg=(250,250,247); ink=(10,10,10); lime=(190,242,100); amber=(245,158,11)
    im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im)
    # left panel black
    d.rectangle([0,0,440,H],fill=ink)
    d.rectangle([0,0,14,H],fill=lime)
    fl=font("mono",20,"Medium")
    d.text((52,48),"CLAUDE CODE",font=fl,fill=lime)
    d.text((52,76),"AFTER EVERY TURN",font=fl,fill=(160,160,160))
    fb=font("black",92)
    d.text((48,150),"5",font=font("black",210),fill=lime)
    d.text((52,390),"CHECKS.",font=font("black",80),fill=(255,255,255))
    d.text((52,500),"Warns,",font=font("space",38,"Bold"),fill=(255,255,255))
    d.text((52,544),"never blocks.",font=font("space",38,"Bold"),fill=lime)
    d.text((52,612),"~0.06s / turn",font=font("mono",22,"Medium"),fill=(160,160,160))
    # right checklist
    x=482; y=56; rowh=104
    fi=font("space",29,"Bold")
    for i,c in enumerate(CHECKS):
        yy=y+i*rowh
        # check icon circle
        cx=x+26; cy=yy+34
        d.ellipse([cx-26,cy-26,cx+26,cy+26],fill=ink)
        d.line([(cx-12,cy+1),(cx-4,cy+10),(cx+13,cy-9)],fill=lime,width=6,joint="curve")
        d.text((x+74,cy),c,font=fi,fill=ink,anchor="lm")
        if i<4: d.line([(x+74,yy+rowh-14),(W-48,yy+rowh-14)],fill=(226,226,220),width=2)
    d.text((x+74,y+5*rowh-4),"Gap: Codex edits not covered yet",font=font("inter",22,"SemiBold"),fill=(190,40,60),anchor="lm")
    im.save(OUT+"/still-b-bold-checklist.png")

diagram(); bold()
