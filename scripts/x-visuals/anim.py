
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import os
OUT="/workspace/x-daily-posts/alt-2026-12-12"
FR=OUT+"/frames"; os.makedirs(FR,exist_ok=True)
G="/usr/share/fonts/truetype/sand-box/google/"
def font(name,size,w=None):
    p={"space":G+"Space Grotesk/SpaceGrotesk-VariableFont_wght.ttf","mono":G+"JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf",
       "inter":G+"Inter/Inter-VariableFont_opsz,wght.ttf"}[name]
    f=ImageFont.truetype(p,size)
    if w: f.set_variation_by_name(w)
    return f
CHECKS=[["Swallowed errors"],["Hard-coded machine paths"],["Python fn >80 lines","or >25 branches"],
        ["6-line block copied twice"],["Old debt baselined:","flag only NEW breaks"]]
W,H=1280,720; FPS=30; N=90  # 3.0 s
def clamp(x,a=0,b=1): return max(a,min(b,x))
def ease(x): x=clamp(x); return 1-(1-x)**3
def mix(c1,c2,t): return tuple(int(round(a+(b-a)*t)) for a,b in zip(c1,c2))

BG=(8,12,24); GRID=(18,26,44); PANEL=(15,22,40); BORDER=(40,52,80)
INK=(226,232,240); MUT=(120,134,160); CYAN=(34,211,238); AMBER=(251,191,36); AMBERBG=(60,45,10)
GREEN=(52,211,153); ROSE=(251,113,133)

top=170; bot=600; cy=(top+bot)//2
n1=(36,196); n2=(272,164); px0=490; px1=1030; n3x=1064; n3w=180

def glow_layer(items):
    g=Image.new("RGB",(W,H),(0,0,0)); gd=ImageDraw.Draw(g)
    for kind,xy,col,inten in items:
        if inten<=0: continue
        c=tuple(int(v*inten) for v in col)
        if kind=="r": gd.rounded_rectangle(xy,radius=18,outline=c,width=10)
        else: gd.ellipse(xy,fill=c)
    return g.filter(ImageFilter.GaussianBlur(14))

def frame(i):
    t=i/FPS
    fade = 1.0
    back = ease((t-2.75)/0.25)
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    for x in range(16,W,32):
        for y in range(16,H,32):
            d.point((x,y),fill=GRID)
    glows=[]
    d.text((48,40),"AFTER EVERY CLAUDE CODE TURN",font=font("mono",20,"Medium"),fill=mix(BG,CYAN,fade))
    d.text((46,68),"End-of-turn checks",font=font("space",46,"Bold"),fill=mix(BG,INK,fade))

    a1=ease((t-0.15)/0.25)*fade
    a2=ease((t-0.55)/0.25)*fade
    def conn(x1,x2,y,prog,col):
        base=mix(BG,BORDER,fade)
        d.line([(x1,y),(x2,y)],fill=base,width=4)
        if prog>0:
            xe=x1+(x2-x1)*prog
            d.line([(x1,y),(xe,y)],fill=mix(BG,col,fade),width=4)
            if prog<1:
                glows.append(("c",[xe-9,y-9,xe+9,y+9],col,fade))
                d.ellipse([xe-6,y-6,xe+6,y+6],fill=mix(BG,col,fade))
        d.polygon([(x2+8,y),(x2-4,y-8),(x2-4,y+8)],fill=mix(BG,col if prog>=1 else BORDER,fade))
    conn(n1[0]+n1[1],n2[0]-10,cy,ease((t-0.35)/0.2),CYAN)
    conn(n2[0]+n2[1],px0-12,cy,ease((t-0.75)/0.2),CYAN)

    b=[n1[0],cy-75,n1[0]+n1[1],cy+75]
    glows.append(("r",b,CYAN,0.9*a1))
    d.rounded_rectangle(b,radius=18,fill=mix(BG,PANEL,fade),outline=mix(mix(BG,BORDER,fade),CYAN,a1),width=3)
    m=n1[0]+n1[1]/2
    d.text((m,cy-22),"Claude Code",font=font("space",28,"Bold"),fill=mix(BG,INK,fade),anchor="mm")
    d.text((m,cy+18),"turn ends",font=font("space",28,"Bold"),fill=mix(BG,CYAN,fade),anchor="mm")
    b=[n2[0],cy-75,n2[0]+n2[1],cy+75]
    glows.append(("r",b,CYAN,0.9*a2))
    d.rounded_rectangle(b,radius=18,fill=mix(BG,PANEL,fade),outline=mix(mix(BG,BORDER,fade),CYAN,a2),width=3)
    m=n2[0]+n2[1]/2
    d.text((m,cy-22),"Checker",font=font("space",32,"Bold"),fill=mix(BG,INK,fade),anchor="mm")
    d.text((m,cy+18),"runs 5 checks",font=font("inter",20,"Medium"),fill=mix(BG,MUT,fade),anchor="mm")

    d.rounded_rectangle([px0,top-12,px1,bot+12],radius=20,fill=mix(BG,PANEL,fade),outline=mix(BG,BORDER,fade),width=2)
    rowh=(bot-top)/5
    for k,c in enumerate(CHECKS):
        tk=0.95+k*0.22
        a=ease((t-tk)/0.2)*fade
        y0=top+k*rowh+5; y1=top+(k+1)*rowh-5; mid=(y0+y1)/2
        rowbg=mix(BG,(20,29,52),fade)
        d.rounded_rectangle([px0+12,y0,px1-12,y1],radius=12,fill=rowbg,outline=mix(rowbg,AMBER,a*0.8),width=2)
        ccx=px0+40
        if a>0.5:
            d.ellipse([ccx-17,mid-17,ccx+17,mid+17],fill=mix(mix(BG,(30,41,66),fade),GREEN,a))
            d.line([(ccx-8,mid+1),(ccx-3,mid+7),(ccx+9,mid-6)],fill=(6,20,14),width=4,joint="curve")
        else:
            d.ellipse([ccx-17,mid-17,ccx+17,mid+17],fill=mix(BG,(30,41,66),fade))
            d.text((ccx,mid),str(k+1),font=font("space",19,"Bold"),fill=mix(BG,INK,fade),anchor="mm")
        txt_idle=mix(BG,MUT,fade*0.9)
        fc=font("inter",22,"SemiBold")
        if len(c)==1:
            d.text((px0+70,mid),c[0],font=fc,fill=mix(txt_idle,INK,a),anchor="lm")
        else:
            d.text((px0+70,mid-14),c[0],font=fc,fill=mix(txt_idle,INK,a),anchor="lm")
            d.text((px0+70,mid+14),c[1],font=fc,fill=mix(txt_idle,INK,a),anchor="lm")
        if a>0:
            bw=78; bx1=px1-26; bx0=bx1-bw
            off=int((1-a)*14)
            d.rounded_rectangle([bx0+off,mid-16,bx1+off,mid+16],radius=8,fill=mix(rowbg,AMBER,a))
            d.text(((bx0+bx1)/2+off,mid),"WARN",font=font("mono",17,"Bold"),fill=mix(rowbg,(30,20,0),a),anchor="mm")
    p3=ease((t-1.95)/0.15)
    conn(px1,n3x-10,cy,p3,AMBER)
    a3=ease((t-2.05)/0.25)*fade
    b=[n3x,cy-95,n3x+n3w,cy+95]
    glows.append(("r",b,AMBER,0.9*a3))
    d.rounded_rectangle(b,radius=18,fill=mix(mix(BG,PANEL,fade),AMBERBG,a3),outline=mix(mix(BG,BORDER,fade),AMBER,a3),width=3)
    m=n3x+n3w/2
    d.text((m,cy-50),"NUDGE",font=font("mono",22,"Bold"),fill=mix(BG,AMBER,fade),anchor="mm")
    d.text((m,cy-10),"Warns,",font=font("space",29,"Bold"),fill=mix(BG,INK,fade),anchor="mm")
    d.text((m,cy+26),"never blocks",font=font("space",29,"Bold"),fill=mix(BG,INK,fade),anchor="mm")
    d.text((m,cy+64),"~0.06s/turn",font=font("mono",19,"Medium"),fill=mix(BG,MUT,fade),anchor="mm")
    af=ease((t-2.15)/0.25)*fade
    d.text((48,660),"Tests: 107 run · 106 pass · 1 skip",font=font("inter",22,"Medium"),fill=mix(BG,MUT,af),anchor="lm")
    d.text((W-44,660),"Gap: Codex edits not covered yet",font=font("inter",22,"SemiBold"),fill=mix(BG,ROSE,af),anchor="rm")

    im=ImageChops.add(im,glow_layer(glows))
    if back>0:
        im=Image.blend(im,IDLE,back)
    return im

IDLE=None
IDLE=frame(0)
for i in range(N):
    frame(i).save(f"{FR}/f{i:03d}.png")
print("ok")
