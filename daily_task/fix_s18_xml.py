import zipfile, re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')
desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
SRC = os.path.join(desktop, '瑞瑞月度工作彙報_美化版.pptx')
TMP = os.path.join(desktop, '_s18xml_fixed.pptx')
# Read the original pptx
with zipfile.ZipFile(SRC) as z:
    names = z.namelist()
    data = {n: z.read(n) for n in names}
# Build new slide 18 XML using minimal valid PPTX XML structure
# Use same namespace declarations as existing slides
ns = 'xmlns="http://schemas.openxmlformats.org/presentationml/2006/main" '
ns += 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
ns += 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
# Build shapes for slide 18 - two column layout
def rect_xml(x,y,cx,cy,fill=None,line=None):
    f = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else '<a:noFill/>'
    l = f'<a:ln w="12700"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>' if line else '<a:noFill/>'
    return f'''<p:sp xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
  <p:nvSpPr><p:cNvPr id="1" name=""/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
  <p:spPr>
    <a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
    <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
    {f}{l}
  </p:spPr>
  <p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody>
</p:sp>'''
def text_xml(x,y,cx,cy,text,sz=1200,bold=False,color="333333",align="l"):
    ha = {"l":"l","c":"ctr","r":"r"}.get(align,"l")
    f = f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>' if color else '<a:noFill/>'
    b = '<a:latin lang="zh-CN" panose="08000001000000000000" pitchFamily="34" charset="-122\"/>'
    return f'''<p:sp xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
  <p:nvSpPr><p:cNvPr id="2" name="TextBox"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
  <p:spPr>
    <a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
    <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
    <a:noFill/>
  </p:spPr>
  <p:txBody>
    <a:bodyPr wrap="square" rtlCol="0"/>
    <a:lstStyle/>
    <a:p>
      <a:pPr algn="{ha}"/>
      <a:r>
        <a:rPr lang="zh-CN" sz="{sz}" b="{str(bold).lower()}" dirty="0">
          {f}
          <a:latin lang="zh-CN" panose="08000001000000000000" pitchFamily="34" charset="-122"/>
        </a:rPr>
        <a:t>{text}</a:t>
      </a:r>
    </a:p>
  </p:txBody>
</p:sp>'''
def multiline_xml(x,y,cx,cy,lines,sz=900,color="566778"):
    f = f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
    b = '<a:latin lang="zh-CN" panose="08000001000000000000" pitchFamily="34" charset="-122"/>'
    paras = ''
    for i,line in enumerate(lines):
        algn = 'l'
        paras += f'''<a:p>
          <a:pPr algn="{algn}"/>
          <a:r>
            <a:rPr lang="zh-CN" sz="{sz}" dirty="0">{f}{b}</a:rPr>
            <a:t>{line}</a:t>
          </a:r>
        </a:p>'''
    return f'''<p:sp xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
  <p:nvSpPr><p:cNvPr id="3" name="TextBox2"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
  <p:spPr>
    <a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
    <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
    <a:noFill/>
  </p:spPr>
  <p:txBody>
    <a:bodyPr wrap="square" rtlCol="0"/>
    <a:lstStyle/>
    {paras}
  </p:txBody>
</p:sp>'''
# EMU constants
E = 914400
x=0; y=0; cx=12192000; cy=6858000  # slide 13.33 x 7.5
# Build all shape XMLs
shapes = []
sid = 1
def next_id():
    global sid; sid+=1; return sid-1
# Background
shapes.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{next_id()}" name="bg"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="12192000" cy="6858000"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
# Navy top bar
shapes.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{next_id()}" name=""/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="12192000" cy="822960"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="173D6E"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
# Orange line
shapes.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{next_id()}" name=""/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="822960"/><a:ext cx="12192000" cy="54864"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="F57C00"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
# Title
shapes.append(text_xml(365760,137160,11430000,548640,'四、團隊觀察與性格分析',2200,True,'FFFFFF'))
# Subtitle
shapes.append(text_xml(365760,701040,8000000,274320,'基於全月工作接觸實際觀察',1000,False,'566778'))
# Page number
shapes.append(text_xml(11800800,6500880,320040,274320,'18',900,False,'566778','r'))
# 02組 header
shapes.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{next_id()}" name=""/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="365760" y="1051560"/><a:ext cx="5305920" cy="347760"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="173D6E"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
shapes.append(text_xml(457200,1066800,5200000,280000,'港澳CC02組',1200,True,'FFFFFF'))
# 03組 header
shapes.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{next_id()}" name=""/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="6223360" y="1051560"/><a:ext cx="5578320" cy="347760"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="F57C00"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
shapes.append(text_xml(6322560,1066800,5400000,280000,'港澳CC03組',1200,True,'FFFFFF'))
# 02組成員
c02 = [
    ('173D6E', '陳嘉輝 (Jason哥)  主管', ['做事快狠準，唔拖泥帶水','直接俾方向，唔嘥時間','簡潔匯報，唔好長篇大論','→ 重點清晰 + 結論先行']),
    ('10B981', '楊浩文 (浩文)  CC', ['幽默執行力強，學習意願高','話術參考、逼單時機','→ 持續話術案例支持']),
    ('2E6DB4', '林佳海  CC', ['客氣有禮，耐心細致','家長問題、跟進節奏','→ 分享家長識別方法']),
    ('8B5CF6', '楊禮萍 (阿萍)  CC', ['直接犀利，務實穩健','話術優化、效果評估','→ 提供話術對比參考']),
    ('F57C00', '詹敏玲  CC', ['認真跟單，責任感強','家長跟進、促成時機','→ 分享高效跟單話術']),
]
# 03組成員
c03 = [
    ('F57C00', '周春華 (吉柚哥)  主管', ['主管作風','持續接觸建立信任']),
    ('10B981', '楊溥 (小羊)  CC', ['待全月觀察','持續接觸後補充']),
    ('2E6DB4', '李忠熹 (亦龍)  CC', ['5月預收待查','持續追蹤成交情況']),
    ('8B5CF6', '羅智權 (阿權)  CC', ['待全月觀察','持續接觸後補充']),
    ('DC2626', '劉金雅  CC', ['⚠️ GMV=0，落後，需重點關注','→ 優先教練介入區分能力/動作問題']),
]
row_h = 274320  # 0.30 inches
name_h = 237720  # 0.26 inches
y02 = 1422480
y03 = 1422480
L=365760; W1=5305920  # Left column
L2=6223360; W2=5578320  # Right column
for col,name,lines in c02:
    # Name bar
    shapes.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{next_id()}" name=""/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{L}" y="{y02}"/><a:ext cx="{W1}" cy="{name_h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="{col}"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
    shapes.append(text_xml(L+91440,y02+27432,W1-100000,name_h-50000,name,1000,True,'FFFFFF'))
    y02 += name_h
    bulks = len(lines)*160020+50000
    shapes.append(multiline_xml(L+91440,y02,W1-100000,bulks,lines,900,'566778'))
    y02 += bulks + 70000
for col,name,lines in c03:
    shapes.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{next_id()}" name=""/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{L2}" y="{y03}"/><a:ext cx="{W2}" cy="{name_h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="{col}"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>')
    shapes.append(text_xml(L2+91440,y03+27432,W2-100000,name_h-50000,name,1000,True,'FFFFFF'))
    y03 += name_h
    bulks = len(lines)*160020+50000
    shapes.append(multiline_xml(L2+91440,y03,W2-100000,bulks,lines,900,'566778'))
    y03 += bulks + 70000
# Assemble slide XML
slide_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:ssp xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
  xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:bg><p:bgPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>
  <p:spTree>{''.join(shapes)}</p:spTree>
</p:ssp>'''
# Replace slide 18 in data
data['ppt/slides/slide18.xml'] = slide_xml.encode('utf-8')
# Write new ZIP
with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, c in data.items():
        z.writestr(n, c)
print('Written:', os.path.getsize(TMP))
shutil.copy2(TMP, SRC)
print('Copied to SRC')
# Quick verify
from pptx import Presentation
p = Presentation(SRC)
print('Slides:', len(p.slides))
ok = True
for i,s in enumerate(p.slides):
    of = sum(1 for sh in s.shapes if hasattr(sh,'top') and hasattr(sh,'height') and (sh.top+sh.height)/914400>7.6)
    t = [sh.text.strip() for sh in s.shapes if hasattr(sh,'text') and sh.text.strip()]
    title = t[0][:50] if t else ''
    st = 'OK' if of==0 else 'OVF'
    if of>0: ok=False
    print(i+1,st,title)
print('ALL OK!' if ok else 'HAS OVF!')
