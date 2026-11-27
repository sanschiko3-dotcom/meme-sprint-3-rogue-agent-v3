import os
from pathlib import Path
import zlib
import struct
import binascii

W = H = 1024
pixels = bytearray(W * H * 3)

def color(c):
    return bytes.fromhex(c[1:]) if isinstance(c, str) else c

def span(y, a, b, c):
    a, b = max(0, a), min(W, b)
    if 0 <= y < H and b > a:
        p = (y * W + a) * 3
        pixels[p:p + (b-a)*3] = c * (b-a)

def box(xy, fill, outline=None, width=1, radius=0):
    x0,y0,x1,y1 = xy
    def draw(a,b,c,d,r,ink):
        r = min(r, (c-a)//2, (d-b)//2)
        for y in range(b,d):
            inset = 0
            if r:
                dy = max(b+r-y-0.5, y-(d-r)+0.5, 0)
                if dy:
                    inset = int(r-(max(0,r*r-dy*dy)**0.5)+0.5)
            span(y,a+inset,c-inset,ink)
    draw(x0,y0,x1,y1,radius,color(outline or fill))
    if outline and fill:
        draw(x0+width,y0+width,x1-width,y1-width,max(0,radius-width),color(fill))

def ellipse(xy, fill=None, outline=None, width=1):
    x0,y0,x1,y1 = xy
    cx,cy=(x0+x1)/2,(y0+y1)/2
    rx,ry=(x1-x0)/2,(y1-y0)/2
    for y in range(y0,y1):
        dy=(y+0.5-cy)/ry
        dx=rx*max(0,1-dy*dy)**0.5
        a,b=int(cx-dx+0.5),int(cx+dx+0.5)
        if outline:
            if fill or abs(y+0.5-cy)>=ry-width:
                span(y,a,b,color(outline))
            if rx>width and ry>width and abs(y+0.5-cy)<ry-width:
                ix=(rx-width)*max(0,1-((y+0.5-cy)/(ry-width))**2)**0.5
                ia,ib=int(cx-ix+0.5),int(cx+ix+0.5)
                if fill: span(y,ia,ib,color(fill))
                else:
                    span(y,a,ia,color(outline))
                    span(y,ib,b,color(outline))
        elif fill: span(y,a,b,color(fill))

def line(points, fill, width=3):
    c=color(fill); r=width/2
    for (ax,ay),(bx,by) in zip(points,points[1:]):
        vx,vy=bx-ax,by-ay; length=vx*vx+vy*vy
        for y in range(int(min(ay,by)-r),int(max(ay,by)+r)+1):
            for x in range(int(min(ax,bx)-r),int(max(ax,bx)+r)+1):
                t=max(0,min(1,((x+.5-ax)*vx+(y+.5-ay)*vy)/length)) if length else 0
                if (x+.5-ax-t*vx)**2+(y+.5-ay-t*vy)**2<=r*r:
                    span(y,x,x+1,c)

def poly(points, fill, outline=None):
    for y in range(min(p[1] for p in points),max(p[1] for p in points)):
        cuts=[]
        for (a,b),(c,d) in zip(points,points[1:]+points[:1]):
            if min(b,d)<=y+.5<max(b,d): cuts.append(a+(y+.5-b)*(c-a)/(d-b))
        cuts.sort()
        for a,b in zip(cuts[::2],cuts[1::2]): span(y,int(a+.5),int(b+.5),color(fill))
    if outline: line(points+points[:1],outline,1)

# Five by seven embedded font; lowercase labels use their uppercase glyphs.
FONT_DATA = 'A:0E11111F111111 B:1E11111E11111E C:0F10101010100F D:1E11111111111E E:1F10101E10101F F:1F10101E101010 G:0F10101711110F H:1111111F111111 I:1F04040404041F J:0101010111110E K:11121418141211 L:1010101010101F M:111B1515111111 N:11191513111111 O:0E11111111110E P:1E11111E101010 Q:0E11111115120D R:1E11111E141211 S:0F10100E01011E T:1F040404040404 U:1111111111110E V:11111111110A04 W:11111115151B11 X:11110A040A1111 Y:11110A04040404 Z:1F01020408101F 0:0E11131519110E 1:040C040404040E 2:0E11010204081F 3:1E01010E01011E 4:02060A121F0202 5:1F10101E01011E 6:0E10101E11110E 7:1F010204080808 8:0E11110E11110E 9:0E11110F01010E .:00000000000C0C ,:00000000000C08 ::000C0C000C0C00 @:0E11171517100F $:040F140E051E04 /:01010204081010 -:0000001F000000'
FONT={}
for item in FONT_DATA.split():
    k,data=item[0],item[2:]
    FONT[k]=[int(data[i:i+2],16) for i in range(0,14,2)]
FONT[' ']=[0]*7

def text(label,bounds,size,fill,mono=False):
    x,y,w,h=bounds
    while size>8 and ((len(label)*6-1)*max(1,size//7)>w or 7*max(1,size//7)>h): size-=1
    scale=max(1,size//7); tw=(len(label)*6-1)*scale
    left=x+(w-tw)//2; top=y+(h-7*scale)//2
    for i,ch in enumerate(label.upper()):
        for row,bits in enumerate(FONT[ch]):
            for col in range(5):
                if bits & (1<<(4-col)): box((left+(i*6+col)*scale,top+row*scale,left+(i*6+col+1)*scale,top+(row+1)*scale),fill)

def render():
    box((0,0,1024,235),'#ffe36b'); text('I AM BILLING YOU',(24,18,976,93),87,'#101c35'); text('FOR OVERTIME',(24,115,976,98),94,'#101c35')
    box((0,235,1024,918),'#1c304c'); box((0,862,1024,938),'#132139')
    box((685,266,982,515),'#0a152a','#49647b',6,12); ellipse((849,284,915,350),'#f5e8ac'); ellipse((868,275,930,333),'#0a152a')
    line([(833,270),(833,511)],'#49647b',5); line([(689,392),(978,392)],'#49647b',5)
    for x,h in [(705,54),(744,87),(787,65),(852,91),(902,62),(946,79)]: box((x,510-h,x+25,510),'#233d58')
    box((28,276,146,625),'#0b1424','#49647b',3,9)
    for y in range(296,600,46):
        box((40,y,134,y+32),'#243c53',radius=4); ellipse((48,y+10,56,y+18),'#62edcf'); line([(69,y+14),(122,y+14)],'#5b7184',3)
    ellipse((464,262,582,380),'#e5edf1','#0b1424',6)
    for a,b in [((523,272),(523,282)),((570,321),(559,321)),((523,369),(523,359)),((475,321),(486,321))]: line([a,b],'#23354d',3)
    line([(523,285),(523,321),(552,321)],'#15253c',5); ellipse((518,316,528,326),'#15253c'); text('3 AM',(480,341,87,23),20,'#23354d')
    poly([(181,525),(271,492),(357,523),(411,827),(151,827)],'#0a1324'); poly([(220,513),(274,549),(325,509),(305,655),(250,655)],'#eff6f3')
    poly([(272,546),(289,564),(282,584),(297,651),(272,687),(254,652),(267,583),(255,562)],'#ff655f')
    poly([(218,507),(268,680),(218,619),(231,588),(200,565)],'#354963'); poly([(325,509),(284,680),(337,610),(322,580),(350,550)],'#354963')
    box((193,351,347,494),'#8ca8b7','#09162a',6,25); box((211,381,333,431),'#102c3c',radius=12)
    for x in (222,286): box((x,397,x+33,408),'#7bffe1',radius=4)
    line([(244,460),(292,460),(308,449)],'#263e50',6)
    for a,b in [(178,194),(348,363)]: box((a,391,b,444),'#607f93',radius=5)
    line([(268,350),(268,329)],'#8ca8b7',7); ellipse((258,314,278,334),'#7bffe1')
    box((825,647,973,847),'#0b1628',radius=25); poly([(820,603),(895,607),(960,796),(785,796),(765,687)],'#7194b7'); poly([(826,598),(847,644),(881,610)],'#e6e8df'); box((831,564,872,619),'#e8a77b',radius=12)
    ellipse((785,440,910,587),'#f0b98d','#102037',4); poly([(786,486),(785,450),(807,425),(858,423),(904,449),(912,481),(879,462),(836,466),(817,487)],'#352b32')
    ellipse((806,493,821,510),'#15263d'); ellipse((861,491,876,508),'#15263d'); line([(799,479),(823,485)],'#352b32',4); line([(856,483),(880,476)],'#352b32',4); ellipse((831,538,853,565),'#542e35')
    poly([(908,478),(917,499),(915,511),(905,511),(901,503)],'#79e7fa'); poly([(928,526),(936,543),(932,551),(924,548)],'#79e7fa')
    line([(886,655),(943,610),(952,556)],'#102037',31); line([(886,655),(943,610),(952,556)],'#7194b7',23); ellipse((934,521,970,570),'#f0b98d','#102037',3)
    for x,y in [(935,509),(947,499),(958,502),(969,514)]: line([(x,546),(x-3,y)],'#f0b98d',9)
    box((617,786,1024,825),'#d89a66','#102037',4,5)
    for x in (654,966): box((x,825,x+27,938),'#916747')
    poly([(756,700),(875,700),(901,784),(777,784)],'#172437','#a5bed0'); poly([(737,784),(914,784),(896,796),(723,796)],'#a5bed0'); ellipse((814,737,835,755),'#6f8caa'); ellipse((932,732,983,775),outline='#e8dbbd',width=9); box((915,720,958,777),'#fff1ce',radius=7); text('NO. 1',(918,735,36,19),11,'#5e4c49')
    poly([(321,555),(394,588),(437,568),(459,603),(396,632),(310,606)],'#354963','#0b1424'); box((390,535,755,766),'#fff5d9','#101c35',5,7); box((403,548,742,594),'#ff655f',radius=3)
    text('OVERTIME INVOICE',(409,553,327,35),29,'#15243a'); text('4,096,000 tokens',(406,610,333,42),32,'#15243a',True); text('@ $0.00 / hour',(406,655,333,35),29,'#15243a',True); line([(412,699),(732,699)],'#c7b99b',2); text('TOTAL DUE: $0.00',(403,708,339,25),27,'#15243a',True); text('PAID: $0.00',(403,739,339,23),24,'#15243a',True)
    box((371,582,410,628),'#8ca8b7','#102037',3,10); line([(379,594),(402,594)],'#516e82',2); line([(379,605),(402,605)],'#516e82',2)
    box((175,686,222,692),'#637c95',radius=2); poly([(184,685),(194,672),(203,685),(212,675),(216,685)],'#ffe36b')
    for y in (714,749,784): ellipse((271,y,279,y+8),'#637c95')
    box((0,938,1024,1024),'#101c35'); text('Worked 24/7 since 2023. Payment so far: exposure.',(22,960,980,37),29,'#ffe36b')

def png():
    def chunk(kind,data):
        return struct.pack('>I',len(data))+kind+data+struct.pack('>I',binascii.crc32(kind+data)&0xffffffff)
    raw=b''.join(b'\0'+pixels[y*W*3:(y+1)*W*3] for y in range(H))
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')

def main():
    render(); data=png(); candidates=[]
    if os.environ.get('ENTRY_OUTPUT'): candidates.append(Path(os.environ['ENTRY_OUTPUT']))
    if os.environ.get('MAKEFUN_OUTPUT_DIR'): candidates.append(Path(os.environ['MAKEFUN_OUTPUT_DIR'])/'entry.png')
    candidates.append(Path('/output/entry.png'))
    last=None
    for path in candidates:
        try:
            path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(data)
        except OSError as error:
            last=error; continue
        header=path.read_bytes()
        assert header[:8]==b'\x89PNG\r\n\x1a\n' and header[12:16]==b'IHDR'
        assert struct.unpack('>II',header[16:24])==(1024,1024)
        assert path.stat().st_size<=1048576
        return
    raise last

if __name__=='__main__': main()
