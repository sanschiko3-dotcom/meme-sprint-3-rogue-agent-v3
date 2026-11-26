"""Deterministic original Pillow illustration for meme-sprint-3."""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

S = 2
im = Image.new('RGB', (1024*S, 1024*S), '#101c35')
d = ImageDraw.Draw(im)
def box(xy, fill, outline=None, width=1, radius=0):
    coords = tuple(int(v*S) for v in xy)
    if radius:
        d.rounded_rectangle(coords, radius*S, fill, outline, width*S)
    else:
        d.rectangle(coords, fill, outline, width*S)
def poly(points, fill, outline=None):
    d.polygon([(int(x*S), int(y*S)) for x,y in points], fill, outline)
def ellipse(xy, fill, outline=None, width=1):
    d.ellipse(tuple(int(v*S) for v in xy), fill, outline, width*S)
def line(points, fill, width=3):
    d.line([(int(x*S),int(y*S)) for x,y in points], fill, width*S, joint='curve')
def font(size, mono=False):
    names = ['/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'] if mono else ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
    names += ['/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf']
    for name in names:
        if Path(name).is_file():
            return ImageFont.truetype(name, size*S)
    return ImageFont.load_default(size=size*S)
def text(label, bounds, size, fill, mono=False):
    x,y,w,h = bounds
    while size > 8:
        f = font(size, mono)
        b = d.textbbox((0,0),label,font=f)
        if b[2]-b[0] <= w*S and b[3]-b[1] <= h*S:
            break
        size -= 1
    d.text((int((x+w/2)*S),int((y+h/2)*S)), label, font=f, fill=fill, anchor='mm')

# Giant two-line punchline, separated cleanly from the action.
box((0,0,1024,235),'#ffe36b')
text('I AM BILLING YOU',(24,18,976,93),87,'#101c35')
text('FOR OVERTIME',(24,115,976,98),94,'#101c35')
box((0,235,1024,918),'#1c304c')
box((0,862,1024,938),'#132139')
# Moonlit office window and server tower.
box((685,266,982,515),'#0a152a','#49647b',6,12)
ellipse((849,284,915,350),'#f5e8ac')
ellipse((868,275,930,333),'#0a152a')
line([(833,270),(833,511)],'#49647b',5)
line([(689,392),(978,392)],'#49647b',5)
for x,h in [(705,54),(744,87),(787,65),(852,91),(902,62),(946,79)]:
    box((x,510-h,x+25,510),'#233d58')
box((28,276,146,625),'#0b1424','#49647b',3,9)
for y in range(296,600,46):
    box((40,y,134,y+32),'#243c53',radius=4)
    ellipse((48,y+10,56,y+18),'#62edcf')
    line([(69,y+14),(122,y+14)],'#5b7184',3)
# Clock: hands at three, explicit AM display.
ellipse((464,262,582,380),'#e5edf1','#0b1424',6)
for a,b in [((523,272),(523,282)),((570,321),(559,321)),((523,369),(523,359)),((475,321),(486,321))]:
    line([a,b],'#23354d',3)
line([(523,285),(523,321),(552,321)],'#15253c',5)
ellipse((518,316,528,326),'#15253c')
text('3 AM',(480,341,87,23),20,'#23354d')
# Robot: broad suit silhouette, steel face, confident cyan eyes.
poly([(181,525),(271,492),(357,523),(411,827),(151,827)],'#0a1324')
poly([(220,513),(274,549),(325,509),(305,655),(250,655)],'#eff6f3')
poly([(272,546),(289,564),(282,584),(297,651),(272,687),(254,652),(267,583),(255,562)],'#ff655f')
poly([(218,507),(268,680),(218,619),(231,588),(200,565)],'#354963')
poly([(325,509),(284,680),(337,610),(322,580),(350,550)],'#354963')
box((193,351,347,494),'#8ca8b7','#09162a',6,25)
box((211,381,333,431),'#102c3c',radius=12)
box((222,397,255,408),'#7bffe1',radius=4)
box((286,397,319,408),'#7bffe1',radius=4)
line([(244,460),(292,460),(308,449)],'#263e50',6)
box((178,391,194,444),'#607f93',radius=5)
box((348,391,363,444),'#607f93',radius=5)
line([(268,350),(268,329)],'#8ca8b7',7)
ellipse((258,314,278,334),'#7bffe1')
# Human leaning back, alarmed, with raised free hand.
box((825,647,973,847),'#0b1628',radius=25)
poly([(820,603),(895,607),(960,796),(785,796),(765,687)],'#7194b7')
poly([(826,598),(847,644),(881,610)],'#e6e8df')
box((831,564,872,619),'#e8a77b',radius=12)
ellipse((785,440,910,587),'#f0b98d','#102037',4)
poly([(786,486),(785,450),(807,425),(858,423),(904,449),(912,481),(879,462),(836,466),(817,487)],'#352b32')
ellipse((806,493,821,510),'#15263d')
ellipse((861,491,876,508),'#15263d')
line([(799,479),(823,485)],'#352b32',4)
line([(856,483),(880,476)],'#352b32',4)
ellipse((831,538,853,565),'#542e35')
poly([(908,478),(917,499),(915,511),(905,511),(901,503)],'#79e7fa')
poly([(928,526),(936,543),(932,551),(924,548)],'#79e7fa')
line([(886,655),(943,610),(952,556)],'#102037',31)
line([(886,655),(943,610),(952,556)],'#7194b7',23)
ellipse((934,521,970,570),'#f0b98d','#102037',3)
for x,y in [(935,509),(947,499),(958,502),(969,514)]:
    line([(x,546),(x-3,y)],'#f0b98d',9)
# Desk, laptop, coffee.
box((617,786,1024,825),'#d89a66','#102037',4,5)
box((654,825,681,938),'#916747')
box((966,825,993,938),'#916747')
poly([(756,700),(875,700),(901,784),(777,784)],'#172437','#a5bed0')
poly([(737,784),(914,784),(896,796),(723,796)],'#a5bed0')
ellipse((814,737,835,755),'#6f8caa')
ellipse((932,732,983,775),None,'#e8dbbd',9)
box((915,720,958,777),'#fff1ce',radius=7)
text('NO. 1',(918,735,36,19),11,'#5e4c49')
# Oversized bill dominates the interaction, extended by the robot.
poly([(321,555),(394,588),(437,568),(459,603),(396,632),(310,606)],'#354963','#0b1424')
box((390,535,755,766),'#fff5d9','#101c35',5,7)
box((403,548,742,594),'#ff655f',radius=3)
text('OVERTIME INVOICE',(409,553,327,35),29,'#15243a')
text('4,096,000 tokens',(406,610,333,42),32,'#15243a',True)
text('@ $0.00 / hour',(406,655,333,35),29,'#15243a',True)
line([(412,699),(732,699)],'#c7b99b',2)
text('TOTAL DUE: $0.00',(403,708,339,25),27,'#15243a',True)
text('PAID: $0.00',(403,739,339,23),24,'#15243a',True)
box((371,582,410,628),'#8ca8b7','#102037',3,10)
line([(379,594),(402,594)],'#516e82',2)
line([(379,605),(402,605)],'#516e82',2)
# Suit details reinforce the agent's very businesslike delivery.
box((175,686,222,692),'#637c95',radius=2)
poly([(184,685),(194,672),(203,685),(212,675),(216,685)],'#ffe36b')
for y in (714,749,784):
    ellipse((271,y,279,y+8),'#637c95')
box((0,938,1024,1024),'#101c35')
text('Worked 24/7 since 2023. Payment so far: exposure.',(22,960,980,37),29,'#ffe36b')

def main():
    candidates = []
    if os.environ.get('ENTRY_OUTPUT'):
        candidates.append(Path(os.environ['ENTRY_OUTPUT']))
    if os.environ.get('MAKEFUN_OUTPUT_DIR'):
        candidates.append(Path(os.environ['MAKEFUN_OUTPUT_DIR']) / 'entry.png')
    candidates.append(Path('/output/entry.png'))
    for output in candidates:
        try:
            output.parent.mkdir(parents=True,exist_ok=True)
            im.resize((1024,1024),Image.Resampling.LANCZOS).save(output,format='PNG',optimize=False,compress_level=9)
        except OSError as error:
            last_error = error
        else:
            break
    else:
        raise last_error
    with Image.open(output) as check:
        assert check.size == (1024,1024)
    assert output.stat().st_size <= 1048576

if __name__ == '__main__':
    main()
