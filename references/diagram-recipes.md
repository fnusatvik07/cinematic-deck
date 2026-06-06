# Diagram recipes — reusable patterns for ANY topic

Diagrams are where decks win or look generic. These are **proven, copy-paste scaffolds** built
only from `engine.py` helpers (`card, rrect, line, arrow, txt, badge, logo_chip, ensure_icon,
GLYPH, stat`). Each returns inner SVG → drop into `diagram_slide(kicker, title, INNER, caption)`.
Adapt labels/colours to the topic; pull logos with `ensure_icon("<name>")`.

Rules that keep them readable: ≤ ~6 nodes per diagram; one accent colour per group; **elevation**
(panels lighter than bg, children lighter than panels); labels short; lots of breathing room.

## 1. Horizontal flow  (A → B → C → D)
```python
def diag_flow(steps):   # steps = [(title, sub, icon_name_or_None, glyph_or_None, color), ...]
    n=len(steps); cw=250; gap=(W-160-cw*n)/(n-1); x0=80; y=230; ch=150; b=[]
    for i,(t,s,ic,gl,c) in enumerate(steps):
        x=x0+i*(cw+gap)
        b.append(f'<g filter="url(#ds)">'+rrect(x,y,cw,ch,14,fill="url(#cardg)",stroke=c,sw=1.8)+'</g>')
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="6" rx="3" fill="{c}"/>')
        if ic:  b.append(logo_chip(x+cw/2,y+54,64,ensure_icon(ic)))
        elif gl: b.append(GLYPH[gl](x+cw/2,y+54,0.7,c))
        b.append(txt(x+cw/2,y+ch-40,t,21,WHITE,FAM_BODY,700,"middle"))
        b.append(txt(x+cw/2,y+ch-18,s,14,CAP,FAM_BODY,400,"middle"))
        if i<n-1: b.append(arrow(x+cw+6,y+ch/2,x+cw+gap-6,GOLD))
    return "\n".join(b)
# diag_flow([("Source","raw events",None,"box",BLUE),("Queue","buffer","apache-kafka",None,GOLD),...])
```

## 2. Two-column comparison  (X vs Y)
```python
def diag_compare(left, right):   # each = (TITLE, accent, [bullet,...])
    pw=510; gap=60; x0=(W-(2*pw+gap))/2; y=196; h=350; b=[]
    for col,(title,acc,bullets) in zip((x0,x0+pw+gap),(left,right)):
        b.append(f'<g filter="url(#ds)">'+rrect(col,y,pw,h,16,fill="url(#cardg)",stroke=BORDER1,sw=1.5)+'</g>')
        b.append(f'<rect x="{col}" y="{y}" width="{pw}" height="6" rx="3" fill="{acc}"/>')
        b.append(txt(col+28,y+46,title,24,WHITE,FAM_DISPLAY,400)); yy=y+96
        for bl in bullets:
            b.append(f'<circle cx="{col+34}" cy="{yy-5}" r="4" fill="{acc}"/>')
            for ln in wrap(bl,F_REG,18,pw-92): b.append(txt(col+50,yy,ln,18,CAP,FAM_BODY,400)); yy+=23
            yy+=14
    b.append(txt(W/2,y+h/2+6,"VS",30,CREAM,FAM_DISPLAY,400,"middle",filt="hglowG"))
    return "\n".join(b)
```

## 3. Nested panel  (system → groups → children, e.g. a cluster)
```python
def diag_nested(panel_label, groups):  # groups = [(name, [child_label,...]), ...]
    cx0,cy0,cw,chh=110,175,W-220,410; b=[rrect(cx0,cy0,cw,chh,18,fill="#0B2338",stroke=BLUE,sw=2)]
    b.append(txt(cx0+24,cy0+34,panel_label,16,SKYBLUE,FAM_BODY,700,spacing=3))
    n=len(groups); gw=(cw-80-(n-1)*30)/n
    for j,(name,kids) in enumerate(groups):
        gx=cx0+40+j*(gw+30)
        b.append(f'<g filter="url(#ds)">'+rrect(gx,cy0+70,gw,chh-110,12,fill=SURF1,stroke=BORDER2,sw=1.6)+'</g>')
        b.append(txt(gx+18,cy0+100,name,15,WHITE,FAM_BODY,700,spacing=2))
        for k,kid in enumerate(kids):
            ky=cy0+130+k*70
            b.append(rrect(gx+18,ky,gw-36,56,8,fill=SURF2,stroke=BLUE,sw=1.4))
            b.append(txt(gx+gw/2,ky+34,kid,15,SKYBLUE,FAM_BODY,700,"middle"))
    return "\n".join(b)
```

## 4. Grid of cards  (features, services, tools)
```python
def diag_grid(items, cols=3):   # items = [(title, sub, icon_or_None, glyph_or_None, color), ...]
    cw=(W-200-(cols-1)*24)/cols; ch=120; x0=100; y0=200; b=[]
    for i,(t,s,ic,gl,c) in enumerate(items):
        r,col=divmod(i,cols); x=x0+col*(cw+24); y=y0+r*(ch+22)
        b.append(f'<g filter="url(#ds)">'+rrect(x,y,cw,ch,14,fill="url(#cardg)",stroke=BORDER1,sw=1.5)+'</g>')
        b.append(f'<rect x="{x}" y="{y}" width="6" height="{ch}" rx="3" fill="{c}"/>')
        if ic: b.append(logo_chip(x+48,y+ch/2,46,ensure_icon(ic)))
        elif gl: b.append(GLYPH[gl](x+50,y+ch/2,0.46,c))
        b.append(txt(x+84,y+ch/2-4,t,19,WHITE,FAM_BODY,700)); b.append(txt(x+84,y+ch/2+18,s,14,CAP,FAM_BODY,400))
    return "\n".join(b)
```

## 5. Hub & spoke / radial  (one centre, N satellites)
```python
import math
def diag_radial(center_label, spokes, accent=GOLD):  # spokes = ["label", ...]
    cx,cy,r=W/2,372,118; b=[f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SURF1}" stroke="{BLUE}" stroke-width="2.4"/>']
    b.append(txt(cx,cy+6,center_label,20,WHITE,FAM_BODY,700,"middle"))
    n=len(spokes)
    for i,s in enumerate(spokes):
        a=math.radians(-90+i*360/n); ox,oy=cx+(r+150)*math.cos(a),cy+(r+150)*0.62*math.sin(a)
        w=tw(s,F_SEMI,17)+38
        b.append(rrect(ox-w/2,oy-21,w,42,21,fill=SURF2,stroke=accent,sw=1.4))
        b.append(txt(ox,oy+6,s,17,CREAM,FAM_BODY,700,"middle"))
    return "\n".join(b)
```

## 6. Stat row  (3 big numbers)
```python
def diag_stats(triples):   # [(num, label, color), ...]  (use 3)
    cw=360; gap=28; x0=(W-(3*cw+2*gap))/2; y=322; b=[]
    for i,(num,label,c) in enumerate(triples):
        x=x0+i*(cw+gap)
        b.append(txt(x+cw/2,y,num,92,c,FAM_DISPLAY,400,"middle",filt="hglowG"))
        for j,ln in enumerate(wrap(label,F_REG,19,cw-20)): b.append(txt(x+cw/2,y+48+j*26,ln,19,CAP,FAM_BODY,500,"middle"))
    return "\n".join(b)
```

## 7. Timeline  (milestones on a line)
```python
def diag_timeline(stops):   # [(year, label, icon_or_None), ...]
    y=380; x0=130; x1=W-130; n=len(stops); step=(x1-x0)/(n-1); b=[line(x0,y,x1,y,STEEL,3,0.7)]
    for i,(yr,label,ic) in enumerate(stops):
        x=x0+i*step; b.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{GOLD}"/>')
        b.append(txt(x,y-90,yr,20,GOLD,FAM_DISPLAY,400,"middle"))
        if ic: b.append(logo_chip(x,y-52,38,ensure_icon(ic)))
        for j,ln in enumerate(wrap(label,F_REG,18,180)): b.append(txt(x,y+44+j*22,ln,18,WHITE,FAM_BODY,600,"middle"))
    return "\n".join(b)
```

## 8. Layered stack  (bottom-up layers, e.g. infra stacks)
```python
def diag_stack(layers, x=W/2-260, w=520):  # layers bottom->top = [(label, sub, color), ...]
    n=len(layers); lh=80; y0=560-n*(lh+8); b=[]
    for i,(label,sub,c) in enumerate(layers):
        y=560-(i+1)*(lh+8)
        b.append(rrect(x,y,w,lh,10,fill=SURF1,stroke=c,sw=1.6))
        b.append(txt(x+24,y+lh/2-2,label,20,WHITE,FAM_BODY,700)); b.append(txt(x+24,y+lh/2+20,sub,14,CAP,FAM_BODY,400))
    return "\n".join(b)
```

**Animated versions:** any of these becomes a GIF by rendering the pattern across frames with a
state that changes (item turns red/vanishes/reappears; a bar grows; a dot travels a spoke). See
`scripts/anim.py` and `assets-ai-anim.md` §4.
