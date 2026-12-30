"""Render editable Markdown to PDF via Pandoc AST, ReportLab and mathematical glyphs."""
import json,subprocess,re,html,hashlib
from pathlib import Path
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from PIL import Image as PILImage
from xml.sax.saxutils import escape
font='/usr/share/fonts/truetype/dejavu/'
for k,n in [('DJ','DejaVuSerif.ttf'),('DJ-Bold','DejaVuSerif-Bold.ttf'),('DJ-Italic','DejaVuSerif-Italic.ttf'),('DJ-BoldItalic','DejaVuSerif-BoldItalic.ttf')]:
    pdfmetrics.registerFont(TTFont(k,font+n))
pdfmetrics.registerFontFamily('DJ',normal='DJ',bold='DJ-Bold',italic='DJ-Italic',boldItalic='DJ-BoldItalic')
st=getSampleStyleSheet()
st.add(ParagraphStyle(name='BodyX',fontName='DJ',fontSize=10.5,leading=13.8,spaceAfter=4,autoLeading='max',textColor=colors.HexColor('#20252a')))
st.add(ParagraphStyle(name='TitleX',fontName='DJ-Bold',fontSize=20,leading=23,spaceAfter=8,textColor=colors.HexColor('#16272f')))
st.add(ParagraphStyle(name='HeadingX',fontName='DJ-Bold',fontSize=13.2,leading=16,spaceBefore=8,spaceAfter=4,keepWithNext=True,textColor=colors.HexColor('#203c4c')))
st.add(ParagraphStyle(name='MetaX',fontName='DJ',fontSize=10,leading=13,spaceAfter=5,textColor=colors.HexColor('#4a555c')))
TMP=Path('pdf/render_math');TMP.mkdir(exist_ok=True)
def math_img(s,display=False):
    s=s.strip()
    s=s.replace('\\ge','\\geq') if '\\geq' not in s else s
    s=s.replace('\\le','\\leq') if '\\leq' not in s else s
    s=re.sub(r'\\text\{([^{}]*)\}',lambda m:r'\mathrm{'+m.group(1).replace(' ',r'\ ')+'}',s)
    s=re.sub(r'\\mathbb\s+([A-Z])',r'\\mathbb{\1}',s)
    # Surrounding mathtext does not implement boxed; typographic emphasis is preserved in preceding prose.
    if s.startswith('\\boxed{') and s.endswith('}'):s=s[7:-1]
    s=s.replace('\\pmod 2',r'\ (\mathrm{mod}\ 2)').replace('\\tfrac', '\\frac').replace('\\dfrac','\\frac')
    key=hashlib.sha256((str(display)+s).encode()).hexdigest()[:18]
    p=TMP/(key+'.png')
    if not p.exists():
        try: math_to_image('$'+s+'$',p,prop=FontProperties(size=11.3 if display else 10.3),dpi=240,format='png',color='#20252a')
        except Exception as e: raise ValueError(f'Formula failed: {s}: {e}') from e
    im=PILImage.open(p);w,h=im.width*72/240,im.height*72/240
    if display and w>480:h*=480/w;w=480
    if not display and h>12.5:w*=12.5/h;h=12.5
    return p,w,h
def inline(seq):
    out=[]
    for n in seq:
        t,c=n['t'],n.get('c')
        if t=='Str':out.append(escape(c))
        elif t in ('Space','SoftBreak'):out.append(' ')
        elif t=='LineBreak':out.append('<br/>')
        elif t=='Strong':out.append('<b>'+inline(c)+'</b>')
        elif t=='Emph':out.append('<i>'+inline(c)+'</i>')
        elif t=='Code':out.append('<font name="Courier" size="9">'+escape(c[1])+'</font>')
        elif t=='Link':out.append('<a href="'+html.escape(c[2][0],quote=True)+'" color="#205079">'+inline(c[1])+'</a>')
        elif t=='Math':
            p,w,h=math_img(c[1]);out.append(f'<img src="{p}" width="{w:.2f}" height="{h:.2f}" valign="middle"/>')
        else:raise ValueError(n)
    return ''.join(out)
def render(src):
    ast=json.loads(subprocess.check_output(['pandoc',str(src),'-t','json']))
    meta=ast['meta'];title=inline(meta['title']['c']);story=[Paragraph(title,st['TitleX'])]
    for key in ('author','date'):story.append(Paragraph(inline(meta[key]['c']),st['MetaX']))
    story.append(Spacer(1,8))
    for b in ast['blocks']:
        t,c=b['t'],b.get('c')
        if t=='Header':story.append(Paragraph(inline(c[2]),st['HeadingX']))
        elif t in ('Para','Plain'):
            if len(c)==1 and c[0]['t']=='Math' and c[0]['c'][0]['t']=='DisplayMath':
                p,w,h=math_img(c[0]['c'][1],True);story.extend([Spacer(1,3),Image(str(p),width=w,height=h),Spacer(1,10)])
            else:story.append(Paragraph(inline(c),st['BodyX']))
        else:raise ValueError(b)
    def footer(canvas,doc):
        canvas.saveState();canvas.setFont('DJ',8);canvas.setFillColor(colors.HexColor('#576773'))
        canvas.drawString(59,37,'W6-D1.R3.H13T-E  |  Research in review')
        canvas.drawRightString(553,37,str(doc.page));canvas.restoreState()
    doc=SimpleDocTemplate(str(Path('pdf')/(src.stem+'.pdf')),pagesize=(612,792),leftMargin=50,rightMargin=50,topMargin=40,bottomMargin=48,title=title,author='Ilakkuvaselvi Manoharan')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
for f in (Path('manuscript.md'),Path('companion/closed-deletion.md'),Path('companion/parity-obstruction.md')):render(f)
