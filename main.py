#!/usr/bin/env python3
"""Sofa Fluff Denial - editorial cartoon PNG, stdlib only (no PIL).
Golden retriever sitting proudly in an exploded sofa cushion, fluff
everywhere, wearing total innocence. Writes /output/entry.png (1024x1024)."""
import os, struct, zlib, math, random
from pathlib import Path
W=H=1024
px=bytearray(W*H*3)
def setp(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(H,y1)):
        base=y*W*3
        for x in range(max(0,x0),min(W,x1)):
            i=base+x*3; px[i:i+3]=bytes(c)
def ellipse(cx,cy,rx,ry,c):
    for y in range(int(cy-ry),int(cy+ry)+1):
        for x in range(int(cx-rx),int(cx+rx)+1):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: setp(x,y,c)
def poly(pts,c):
    ys=[p[1] for p in pts]
    for y in range(min(ys),max(ys)+1):
        nodes=[]
        for (x1,y1),(x2,y2) in zip(pts,pts[1:]+pts[:1]):
            if (y1<=y<y2) or (y2<=y<y1):
                nodes.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        nodes.sort()
        for a,b in zip(nodes[::2],nodes[1::2]):
            for x in range(int(a),int(b)+1): setp(x,y,c)
def line(x0,y0,x1,y1,c,w=5):
    n=max(abs(x1-x0),abs(y1-y0),1)
    for i in range(n+1):
        ellipse(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,w,w,c)
INK=(38,34,40); WALL=(238,228,205); FLOOR=(198,166,128)
SOFA=(96,128,150); SOFA_D=(70,100,122); CUSH=(120,155,180)
GOLD=(222,164,72); GOLD_D=(196,132,48); CREAM=(250,232,196)
FLUFF=(252,250,244); PINK=(238,150,150)
def puff(cx,cy,r,rng):
    for _ in range(14):
        a=rng.uniform(0,6.283); d=rng.uniform(0,r*0.75)
        ellipse(cx+d*math.cos(a),cy+d*math.sin(a)*0.7,rng.uniform(r*0.3,r*0.55),rng.uniform(r*0.22,r*0.4),FLUFF)
def main():
    rng=random.Random(20261216)
    rect(0,0,W,760,WALL); rect(0,760,W,H,FLOOR)
    for x in range(0,W,128): line(x,760,x-60,H,(176,144,104),3)
    # picture frame, crooked
    poly([(120,110),(330,88),(342,268),(132,292)],(150,110,70))
    poly([(142,128),(312,110),(322,250),(152,270)],(196,220,228))
    ellipse(232,180,34,34,(246,206,92))
    # sofa back + arms
    rect(150,430,874,780,SOFA)
    ellipse(150,470,70,120,SOFA_D); ellipse(874,470,70,120,SOFA_D)
    rect(110,560,230,800,SOFA_D); rect(794,560,914,800,SOFA_D)
    # intact cushion left, exploded cushion right
    rect(230,600,470,760,CUSH); line(230,600,470,600,SOFA_D,6)
    poly([(540,620),(800,600),(830,760),(560,780)],(88,118,140))
    poly([(600,640),(700,610),(760,700),(640,740)],(66,92,114))
    # fluff field
    for _ in range(90):
        puff(rng.uniform(120,910),rng.uniform(560,960),rng.uniform(18,52),rng)
    for _ in range(26):
        puff(rng.uniform(80,950),rng.uniform(180,560),rng.uniform(10,30),rng)
    # dog body sitting in the wreckage
    ellipse(512,700,150,165,GOLD)
    ellipse(512,730,95,120,CREAM)
    ellipse(408,850,70,34,GOLD_D); ellipse(616,850,70,34,GOLD_D)
    # tail thumping, innocent
    poly([(640,760),(770,700),(790,740),(660,810)],GOLD_D)
    # head
    ellipse(512,470,138,122,GOLD)
    ellipse(392,470,52,105,GOLD_D); ellipse(632,470,52,105,GOLD_D)  # ears
    ellipse(512,520,82,62,CREAM)  # muzzle
    ellipse(512,492,30,20,INK)    # nose
    line(512,512,512,540,INK,5)
    # smug closed-eye smile: arcs
    for cx in (452,572):
        for t in range(0,181,4):
            a=math.radians(t)
            setp(int(cx+34*math.cos(a)),int(452+20*math.sin(a)),INK)
            setp(int(cx+34*math.cos(a)),int(453+20*math.sin(a)),INK)
            setp(int(cx+34*math.cos(a)),int(454+20*math.sin(a)),INK)
    ellipse(420,505,30,18,PINK); ellipse(604,505,30,18,PINK)
    # tongue of innocence
    ellipse(512,562,26,34,(240,140,150))
    line(512,540,512,580,(214,104,118),4)
    # collar + tag
    rect(440,575,584,600,(178,58,62)); ellipse(512,612,20,20,(244,205,92))
    # speech bubble (empty of guilt)
    ellipse(512,140,270,78,(255,255,255))
    poly([(585,200),(655,200),(615,285)],(255,255,255))
    for cx in (430,512,594): ellipse(cx,140,17,17,(150,150,160))
    # foreground fluff over paws
    for cx,cy,r in [(430,880,55),(600,885,58),(512,915,62),(300,930,48),(730,930,50)]:
        puff(cx,cy,r,rng)
    raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(tag,data):
        c=struct.pack(">I",len(data))+tag+data
        return c+struct.pack(">I",zlib.crc32(tag+data)&0xffffffff)
    png=(b"\x89PNG\r\n\x1a\n"
         +chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))
         +chunk(b"IDAT",zlib.compress(raw,6))
         +chunk(b"IEND",b""))
    out=Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")); out.mkdir(parents=True,exist_ok=True)
    p=out/"entry.png"; p.write_bytes(png); p.chmod(0o644)
    print(f"wrote {p} ({len(png)} bytes)")
if __name__=="__main__":
    main()

# Revision 2026-12-16: reviewed stdlib-only PNG output; logic unchanged.
# Second revision 2026-12-16: confirmed caption and fluff placement before submit.
