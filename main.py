# SPDX-License-Identifier: MIT
import os, zlib, struct, math, random
W=H=1024
buf=bytearray(W*H*3)
def setp(x,y,c,a=255):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3
        if a>=255: buf[i],buf[i+1],buf[i+2]=c
        else:
            t=a/255; buf[i]=int(buf[i]*(1-t)+c[0]*t); buf[i+1]=int(buf[i+1]*(1-t)+c[1]*t); buf[i+2]=int(buf[i+2]*(1-t)+c[2]*t)
def ellipse(cx,cy,rx,ry,c,a=255,rot=0):
    R=int(max(rx,ry))+2; co,si=math.cos(rot),math.sin(rot)
    for y in range(int(cy-R),int(cy+R+1)):
        for x in range(int(cx-R),int(cx+R+1)):
            dx,dy=x-cx,y-cy; u=dx*co+dy*si; v=-dx*si+dy*co
            if (u/rx)**2+(v/ry)**2<=1: setp(x,y,c,a)
def ell_o(cx,cy,rx,ry,c,oc=(58,38,28),w=6,rot=0,a=255):
    ellipse(cx,cy,rx+w,ry+w,oc,a,rot); ellipse(cx,cy,rx,ry,c,a,rot)
def rrect(x0,y0,x1,y1,r,c,a=255):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            dx=max(x0+r-x,0,x-(x1-r)); dy=max(y0+r-y,0,y-(y1-r))
            if dx*dx+dy*dy<=r*r: setp(x,y,c,a)
def rrect_o(x0,y0,x1,y1,r,c,oc=(58,38,28),w=7):
    rrect(x0-w,y0-w,x1+w,y1+w,r+w,oc); rrect(x0,y0,x1,y1,r,c)
def poly(pts,c,a=255):
    ys=[p[1] for p in pts]
    for y in range(int(min(ys)),int(max(ys)+1)):
        xs=[]
        for i in range(len(pts)):
            x1,y1=pts[i]; x2,y2=pts[(i+1)%len(pts)]
            if (y1<=y<y2) or (y2<=y<y1): xs.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        xs.sort()
        for i in range(0,len(xs)-1,2):
            for x in range(int(xs[i]),int(xs[i+1]+1)): setp(x,y,c,a)
def poly_o(pts,c,oc=(58,38,28),w=6):
    poly(pts,c)
    for i in range(len(pts)): line(pts[i][0],pts[i][1],pts[(i+1)%len(pts)][0],pts[(i+1)%len(pts)][1],w,oc)
def line(x1,y1,x2,y2,w,c,a=255):
    r=w/2; L=max(1,math.hypot(x2-x1,y2-y1))
    for y in range(int(min(y1,y2)-r-1),int(max(y1,y2)+r+2)):
        for x in range(int(min(x1,x2)-r-1),int(max(x1,x2)+r+2)):
            t=max(0,min(1,((x-x1)*(x2-x1)+(y-y1)*(y2-y1))/(L*L)))
            if math.hypot(x-(x1+t*(x2-x1)),y-(y1+t*(y2-y1)))<=r: setp(x,y,c,a)
def curve(pts,w,c,a=255):
    # quadratic bezier through 3 pts
    for i in range(101):
        t=i/100; x=(1-t)**2*pts[0][0]+2*(1-t)*t*pts[1][0]+t*t*pts[2][0]; y=(1-t)**2*pts[0][1]+2*(1-t)*t*pts[1][1]+t*t*pts[2][1]
        ellipse(x,y,w/2,w/2,c,a)
INK=(62,40,30)
# background wall gradient + floor
for y in range(H):
    for x in range(W):
        if y<720: c=(int(252-28*y/720),int(232-30*y/720),int(196-22*y/720))
        else:
            t=(y-720)/304; c=(int(196-40*t),int(138-28*t),int(92-18*t))
        i=(y*W+x)*3; buf[i],buf[i+1],buf[i+2]=c
# wallpaper dots / sun rays
for gy in range(40,700,86):
    for gx in range(40+(gy//86%2)*43,1024,86): ellipse(gx,gy,5,5,(255,244,214),90)
# window left with light
rrect_o(52,64,286,352,18,(190,228,238),INK,7)
line(169,64,169,352,8,(255,255,255)); line(52,208,286,208,8,(255,255,255))
ellipse(112,128,34,34,(255,214,92)); ellipse(220,150,44,20,(255,255,255),220); ellipse(255,138,30,16,(255,255,255),220)
poly([(286,352),(560,720),(180,720)],(255,240,180),55)
# floor boards
for yy in range(760,1024,52): line(0,yy,1024,yy-18,3,(150,98,62),120)
# rug
ell_o(512,862,452,132,(176,74,76),INK,7)
ellipse(512,862,398,104,(204,104,96)); ellipse(512,862,330,78,(232,160,132))
for a in range(0,360,24):
    x=512+368*math.cos(math.radians(a)); y=862+92*math.sin(math.radians(a)); ellipse(x,y,9,6,(255,224,178))
# ===== SOFA (teal, behind dog) =====
ellipse(512,806,430,52,(90,50,40),90)  # shadow
rrect_o(92,330,932,690,54,(42,128,134),INK,8)          # back
rrect(112,350,912,500,44,(56,148,152))
# back cushions
rrect_o(132,368,472,566,36,(64,158,160),INK,6)
rrect_o(552,368,892,566,36,(64,158,160),INK,6)
# tuft buttons
for bx in (220,302,384,640,722,804):
    for by in (430,500): ellipse(bx,by,9,9,(30,96,104)); ellipse(bx-3,by-3,3,3,(150,210,210))
# seat cushions: left intact, right EXPLODED/torn
rrect_o(128,566,486,688,30,(76,170,168),INK,7)
rrect_o(538,566,896,688,30,(76,170,168),INK,7)
# torn hole in right cushion: dark jagged cavity + fabric flaps
poly_o([(600,586),(700,570),(790,596),(850,580),(872,640),(800,676),(690,668),(612,650)],(52,36,34),INK,5)
poly_o([(600,586),(668,610),(612,650)],(96,196,192),INK,5)   # flap
poly_o([(850,580),(800,676),(872,640)],(96,196,192),INK,5)
poly_o([(700,570),(760,616),(790,596)],(110,205,200),INK,5)
# arms
rrect_o(66,452,196,724,48,(36,116,124),INK,8); ellipse(131,470,62,34,(66,162,164))
rrect_o(828,452,958,724,48,(36,116,124),INK,8); ellipse(893,470,62,34,(66,162,164))

# VISIBLE torn holes flanking dog (drawn late so fluff/dog don't hide punchline)
poly_o([(150,592),(238,574),(318,600),(330,652),(250,678),(164,664)],(52,36,34),INK,6)
poly_o([(150,592),(214,620),(164,664)],(110,205,200),INK,5)
poly_o([(318,600),(330,652),(262,640)],(110,205,200),INK,5)
poly_o([(700,586),(792,570),(876,598),(884,652),(800,680),(712,664)],(52,36,34),INK,6)
poly_o([(876,598),(884,652),(806,638)],(110,205,200),INK,5)
poly_o([(700,586),(760,618),(712,664)],(110,205,200),INK,5)
# legs
for lx in (140,860): poly_o([(lx,724),(lx+34,724),(lx+26,782),(lx+8,782)],(96,60,38),INK,5)
# sofa shading stripes
for sx in range(150,900,64): line(sx,560,sx,676,4,(30,100,108),70)

def fluff(cx,cy,s,seed=0):
    rnd=random.Random(seed)
    blobs=[(0,0,1.0),(-0.62,0.18,0.66),(0.62,0.16,0.7),(-0.34,-0.42,0.62),(0.36,-0.4,0.66),(0,0.34,0.72)]
    for dx,dy,k in blobs: ellipse(cx+dx*s,cy+dy*s+5,s*k,s*0.78*k,(196,204,220))
    for dx,dy,k in blobs: ellipse(cx+dx*s,cy+dy*s,s*k,s*0.78*k,(255,255,252))
    for dx,dy,k in blobs[:4]: ellipse(cx+dx*s-s*0.22,cy+dy*s-s*0.24,s*0.34*k,s*0.2*k,(255,255,255))
    curve([(cx-s*0.5,cy+s*0.28),(cx,cy+s*0.55),(cx+s*0.5,cy+s*0.26)],3,(205,214,230))
# fluff erupting from torn cushion + airborne
fluff(724,600,74,1); fluff(640,560,46,2); fluff(822,548,52,3); fluff(724,486,40,4)
for i,(x,y,s) in enumerate([(560,470,26),(880,440,30),(946,560,24),(430,430,22),(350,520,20),(930,700,34),(96,760,36),(210,820,44),(820,830,48),(640,900,40),(380,916,36),(512,946,30),(150,640,24),(900,330,20),(300,300,18),(700,300,16)]):
    fluff(x,y,s,10+i)
# small stray bits
rnd=random.Random(7)
for _ in range(90):
    x=rnd.randint(40,984); y=rnd.randint(240,970); s=rnd.randint(4,11)
    ellipse(x,y+2,s,s*0.7,(200,208,224),200); ellipse(x,y,s,s*0.7,(255,255,255),235)

# ===== DOG front-center, sitting proudly =====
ellipse(512,884,238,44,(90,50,40),100)
# tail wagging right, fluffy
curve([(650,800),(790,760),(842,664)],64,INK); curve([(650,800),(790,760),(842,664)],50,(216,156,72))
curve([(700,772),(800,716),(838,668)],26,(246,202,120))
for tx,ty in [(842,664),(826,700),(800,736)]: ellipse(tx,ty,30,22,(250,220,160))
# haunches
ell_o(368,796,104,96,(222,162,76),INK,7,rot=0.35)
ell_o(656,796,104,96,(222,162,76),INK,7,rot=-0.35)
# body
ell_o(512,690,176,196,(232,172,84),INK,8)
ellipse(448,610,86,120,(246,198,118),160,rot=0.3)
# chest cream blaze
ell_o(512,716,102,150,(252,232,196),INK,5)
for i in range(5): curve([(452+i*30,620),(466+i*28,700),(458+i*30,800)],5,(232,200,150),160)
# front legs straight & proud, paws
for lx in (442,582):
    rrect_o(lx-38,700,lx+38,872,34,(232,172,84),INK,7)
    ell_o(lx,876,58,34,(246,198,118),INK,7)
    for t in (-28,0,28): line(lx+t,856,lx+t,884,5,INK)
# side paws
ell_o(330,872,66,36,(246,198,118),INK,7); ell_o(694,872,66,36,(246,198,118),INK,7)
for px in (330,694):
    for t in (-30,0,30): line(px+t,852,px+t,880,5,INK)
# collar + tag (proud)
curve([(414,540),(512,596),(610,540)],30,INK); curve([(414,540),(512,596),(610,540)],20,(196,52,62))
ellipse(512,592,24,24,(255,204,64)); ellipse(512,592,24,24,(255,204,64))
line(512,580,512,604,4,(160,110,20)); ellipse(512,592,7,7,(255,240,170))
# ears floppy
ell_o(368,408,74,138,(196,128,52),INK,8,rot=0.32)
ell_o(656,408,74,138,(196,128,52),INK,8,rot=-0.32)
ellipse(374,420,40,96,(222,160,80),200,rot=0.32); ellipse(650,420,40,96,(222,160,80),200,rot=-0.32)
for i in range(4):
    curve([(340+i*18,330),(322+i*16,430),(348+i*18,510)],5,(160,96,36),170)
    curve([(684-i*18,330),(702-i*16,430),(676-i*18,510)],5,(160,96,36),170)
# head big
ell_o(512,392,172,156,(238,182,92),INK,8)
ellipse(452,320,92,66,(250,212,140),170,rot=-0.3)
# forehead tuft
curve([(470,258),(512,214),(556,258)],26,INK); curve([(470,258),(512,214),(556,258)],16,(246,198,118))
# muzzle cream
ell_o(512,470,104,76,(253,236,204),INK,6)
ellipse(512,436,64,34,(255,246,224))
# nose
ell_o(512,428,42,30,(52,36,34),INK,4); ellipse(496,418,14,9,(255,255,255),220)
# mouth: smug innocent smile, slightly open tongue tip
curve([(512,458),(512,486),(512,492)],6,INK)
curve([(512,490),(468,516),(430,496)],7,INK)
curve([(512,490),(556,516),(594,496)],7,INK)
ell_o(548,512,26,18,(244,128,140),INK,4,rot=0.4)  # tongue peek
# cheeks blush
ellipse(396,470,34,20,(248,160,130),150); ellipse(628,470,34,20,(248,160,130),150)
# eyes: big, looking sideways away from wreck (to viewer left), innocent
for ex in (440,584):
    ell_o(ex,382,40,46,(255,255,255),INK,6)
    ellipse(ex-20,366,21,26,(70,42,26))          # iris shifted left = avoiding eye contact
    ellipse(ex-20,366,11,15,(30,18,14))
    ellipse(ex-27,354,8,10,(255,255,255)); ellipse(ex-8,386,4,5,(255,255,255),220)
    curve([(ex-42,352),(ex,332),(ex+42,352)],7,INK)  # upper lid
# raised innocent eyebrows
curve([(398,318),(440,296),(484,314)],11,(150,92,38))
curve([(540,314),(584,296),(626,318)],11,(150,92,38))
# freckles
for fx,fy in [(452,462),(470,476),(572,462),(554,476)]: ellipse(fx,fy,4,4,(180,130,80))
# halo of innocence (tilted = lying)
for w,c in [(16,INK),(10,(255,214,84))]:
    for a in range(360):
        t=math.radians(a); x=512+118*math.cos(t); y=196+30*math.sin(t)-14*math.cos(t)
        ellipse(x,y,w/2,w/2,c)
# fluff ON head + nose + ear (evidence!)
fluff(428,238,40,31); fluff(612,262,30,32); fluff(512,408,16,33); fluff(356,520,26,34); fluff(664,540,24,35)
fluff(452,830,30,36); fluff(596,852,26,37); fluff(238,616,44,41); fluff(796,612,46,42); fluff(170,560,28,43); fluff(868,540,26,44)
# sparkle innocence stars
def spark(x,y,s):
    poly([(x,y-s),(x+s*0.22,y-s*0.22),(x+s,y),(x+s*0.22,y+s*0.22),(x,y+s),(x-s*0.22,y+s*0.22),(x-s,y),(x-s*0.22,y-s*0.22)],(255,220,90))
spark(300,240,26); spark(724,210,20); spark(250,420,16)

# ===== thought bubble with denial =====
for cx,cy,r in [(676,300,17),(716,262,24),(762,222,32)]:
    ell_o(cx,cy,r,r,(255,255,255),INK,5)
# bubble cloud top-right (over picture corner, keep readable)
for cx,cy,rx,ry in [(838,128,168,86),(740,142,74,60),(936,142,74,60),(838,84,110,52),(838,176,120,50)]:
    ellipse(cx,cy,rx+6,ry+6,INK)
for cx,cy,rx,ry in [(838,128,168,86),(740,142,74,60),(936,142,74,60),(838,84,110,52),(838,176,120,50)]:
    ellipse(cx,cy,rx,ry,(255,255,255))
FONT={
'A':["01110","10001","10001","11111","10001","10001","10001"],'B':["11110","10001","10001","11110","10001","10001","11110"],
'C':["01110","10001","10000","10000","10000","10001","01110"],'E':["11111","10000","10000","11110","10000","10000","11111"],
'F':["11111","10000","10000","11110","10000","10000","10000"],'H':["10001","10001","10001","11111","10001","10001","10001"],
'I':["01110","00100","00100","00100","00100","00100","01110"],'N':["10001","11001","10101","10011","10001","10001","10001"],
'O':["01110","10001","10001","10001","10001","10001","01110"],'R':["11110","10001","10001","11110","10100","10010","10001"],
'S':["01111","10000","10000","01110","00001","00001","11110"],'T':["11111","00100","00100","00100","00100","00100","00100"],
'V':["10001","10001","10001","10001","10001","01010","00100"],' ':["00000"]*7,'.':["00000","00000","00000","00000","00000","01100","01100"],
"'":["00100","00100","01000","00000","00000","00000","00000"]}
def text(s,cx,y,scale,c=(52,38,34)):
    w=len(s)*6*scale-scale; x=cx-w//2
    for ch in s:
        g=FONT.get(ch,FONT[' '])
        for ry,row in enumerate(g):
            for rx,v in enumerate(row):
                if v=='1': rrect(x+rx*scale,y+ry*scale,x+rx*scale+scale-1,y+ry*scale+scale-1,1,c)
        x+=6*scale
text("I HAVE NEVER",838,72,4)
text("SEEN THIS SOFA",838,112,4)
text("BEFORE.",838,152,4)
# caption strip bottom? small torn cushion label arrow
curve([(872,640),(920,600),(946,548)],5,(196,52,62))
poly([(946,548),(922,556),(938,576)],(196,52,62))

out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
raw=b"".join(b"\x00"+bytes(buf[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(t,d): return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b"")
open(os.path.join(out,"entry.png"),"wb").write(png)
print("wrote",os.path.join(out,"entry.png"),len(png))
