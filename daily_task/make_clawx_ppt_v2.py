# -*- coding: utf-8 -*-
"""ClawX AI 学习进度汇报 PPT v2"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 配色
BG_DARK = RGBColor(0x0D,0x1B,0x2A)
ACCENT  = RGBColor(0xF0,0x9E,0x4B)
TEAL    = RGBColor(0x00,0xC8,0xB4)
WHITE   = RGBColor(0xFF,0xFF,0xFF)
LIGHT   = RGBColor(0xF4,0xF6,0xF9)
TDARK   = RGBColor(0x1A,0x2A,0x3A)
TMID    = RGBColor(0x4A,0x5E,0x74)
TLITE   = RGBColor(0x8A,0x9E,0xB0)
GREEN   = RGBColor(0x27,0xAE,0x60)
BLUE    = RGBColor(0x34,0x98,0xDB)
PURPLE  = RGBColor(0x9B,0x59,0xB6)
ORANGE  = RGBColor(0xE6,0x7E,0x22)
CARD    = RGBColor(0x16,0x27,0x3E)

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
AV = "C:/Users/wangzengzeng/.openclaw/media/outbound/fad3c1d2-0191-4f44-8bee-73df8d2356b9.png"

def R(sl, x, y, w, h, fill=None):
    s = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        s.fill.solid(); s.fill.fore_color.rgb = fill
    else:
        s.fill.background()
    s.line.fill.background()
    return s

def T(sl, text, x, y, w, h, sz=12, bold=False, color=TDARK,
      align=PP_ALIGN.LEFT, italic=False, font="Arial", vl=False):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = align
    run = p.add_run(); run.text = text
    run.font.size = Pt(sz); run.font.bold = bold
    run.font.italic = italic; run.font.color.rgb = color; run.font.name = font
    return tb

def TB(sl, x, y, w, h): return sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))

def IMG(sl, path, x, y, w, h):
    sl.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))

def TOP(sl, title, badge=None, bbg=ACCENT):
    R(sl, 0, 0, 13.33, 1.1, BG_DARK)
    T(sl, title, 0.5, 0, 11, 1.1, sz=32, bold=True, color=WHITE, font="Arial Black")
    if badge:
        R(sl, 11.6, 0.28, 1.5, 0.55, bbg)
        T(sl, badge, 11.6, 0.28, 1.5, 0.55, sz=13, bold=True, color=BG_DARK, align=PP_ALIGN.CENTER)

def GRID_BULLETS(sl, x, y, items, color):
    """items: list of (title, desc)"""
    for i, (t, d) in enumerate(items):
        yy = y + i * 0.75
        R(sl, x, yy, 0.18, 0.18, color)
        T(sl, t, x+0.28, yy-0.03, 4.5, 0.35, sz=13, bold=True, color=TDARK)
        T(sl, d, x+0.28, yy+0.3, 4.5, 0.4, sz=11, color=TMID)

# ──────────────────────────── SLIDE 1: 封面 ────────────────────────────
s1 = prs.slides.add_slide(BLANK)
s1.background.fill.solid(); s1.background.fill.fore_color.rgb = BG_DARK
R(s1, 0, 0, 0.16, 7.5, ACCENT)
R(s1, 0.16, 0, 0.04, 7.5, TEAL)
R(s1, 8.5, -0.5, 5.5, 5, CARD)
R(s1, 9.5, 0, 4.5, 4, RGBColor(0x16,0x27,0x3E))
# 头像
cb = s1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.7), Inches(1.8), Inches(2.0), Inches(2.0))
cb.fill.solid(); cb.fill.fore_color.rgb = RGBColor(0,0,0); cb.line.fill.background()
IMG(s1, AV, 0.75, 1.85, 1.9, 1.9)
ring = s1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.65), Inches(1.75), Inches(2.1), Inches(2.1))
ring.fill.background(); ring.line.color.rgb = ACCENT; ring.line.width = Pt(3)
R(s1, 0.7, 3.85, 1.8, 0.45, ACCENT)
T(s1, "ClawX", 0.7, 3.85, 1.8, 0.45, sz=14, bold=True, color=BG_DARK, align=PP_ALIGN.CENTER)
T(s1, "ClawX AI", 3.0, 1.5, 9.5, 1.4, sz=72, bold=True, color=WHITE, font="Arial Black")
T(s1, "学习进度汇报", 3.0, 2.85, 9.5, 0.9, sz=40, color=ACCENT)
T(s1, "2026年5月10日  ·  港澳CC团队 AI 工作助手", 3.0, 3.75, 9.5, 0.55, sz=18, color=TLITE)
R(s1, 3.0, 4.45, 3.5, 0.06, ACCENT)
T(s1, "Powered by OpenClaw  ·  MiniMax M2.7", 3.0, 4.6, 9.5, 0.45, sz=14, italic=True, color=TLITE)

# ──────────────────────────── SLIDE 2: 学习概览 ────────────────────────────
s2 = prs.slides.add_slide(BLANK)
s2.background.fill.solid(); s2.background.fill.fore_color.rgb = LIGHT
TOP(s2, "学习概览  WHAT I'VE LEARNED", "目录")
R(s2, 0.5, 1.3, 0.06, 0.6, ACCENT)
T(s2, "过去一周我主要掌握了以下六大技能模块", 0.7, 1.3, 10, 0.6, sz=17, color=TMID)
cards = [
    ("01","港澳销售FAQ Skill","销售话术 · 异议处理 · 香港本地化",TEAL),
    ("02","CRM 数据转移技术","CDP原生事件 · Vue SPA自动化 · 坐标点击",BLUE),
    ("03","业绩汇报自动化","Excel读取 · 钉钉推送 · 每日定时播报",ACCENT),
    ("04","CC深服注册自动化","两步完成 · 飞书表格写入 · 链接生成",GREEN),
    ("05","配额报表生成","邮件解析 · 图表渲染 · 自动发送",PURPLE),
    ("06","performance-report Skill","新建专属技能 · 定时任务 · 群里播报",ORANGE),
]
for idx,(num,title,desc,color) in enumerate(cards):
    row=idx//3; col=idx%3
    x=0.5+col*4.2; y=2.05+row*2.55
    card=s2.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(3.9),Inches(2.25))
    card.fill.solid(); card.fill.fore_color.rgb=WHITE; card.line.fill.background()
    R(s2, x, y, 3.9, 0.12, color)
    T(s2, num, x+0.2, y+0.25, 0.8, 0.7, sz=36, bold=True, color=color)
    T(s2, title, x+0.2, y+0.95, 3.5, 0.55, sz=15, bold=True, color=TDARK)
    T(s2, desc, x+0.2, y+1.5, 3.5, 0.6, sz=11, color=TMID)

# ──────────────────────────── SLIDE 3: 港澳销售FAQ ────────────────────────────
s3 = prs.slides.add_slide(BLANK)
s3.background.fill.solid(); s3.background.fill.fore_color.rgb = LIGHT
TOP(s3, "01  港澳销售FAQ Skill", "已掌握", TEAL)
card3=s3.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(0.5),Inches(1.25),Inches(5.8),Inches(5.9))
card3.fill.solid(); card3.fill.fore_color.rgb=WHITE; card3.line.fill.background()
R(s3, 0.5, 1.25, 0.12, 5.9, TEAL)
T(s3, "销售话术工具箱", 0.8, 1.35, 5.3, 0.55, sz=20, bold=True, color=TEAL)
T(s3, "涵盖课前 · 课中 · 课后全流程，适配港澳本地化场景", 0.8, 1.9, 5.3, 0.45, sz=12, color=TMID)
GRID_BULLETS(s3, 0.8, 2.4, [
    ("课前预期管理","约课+挖需SOP，开场破冰三问"),
    ("香港本地化语境","呈分试/幼升小/叩门/華夏盃/奧數"),
    ("高频异议处理","贵/考虑/等小朋友/对比别家"),
    ("逼单关单技巧","制造紧迫感·限时优惠·团购氛围"),
    ("付费后跟进","一带N转介绍·打卡督促·回访SOP"),
    ("S1-S9课程体系","对标香港学制，K1-P6完整路径"),
], TEAL)
rc = [
    ("最常被问到的三个问题","要不要报？ / 多少钱？ / 有没有效果？",BG_DARK,ACCENT,WHITE),
    ("香港家长核心痛点","呈分试成绩决定升中Band\n幼升小面试竞争激烈\n课外培训是刚需不是选配",WHITE,TDARK,TDARK),
    ("三性塑造法","重要性：数学思维影响升学\n紧迫性：呈分试不等人\n必要性：校内无法满足需求",WHITE,TDARK,TDARK),
]
for i,(t,c,bg,tc,cc) in enumerate(rc):
    x=6.6; y=1.25+i*1.95
    cr=s3.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(6.1),Inches(1.75))
    cr.fill.solid(); cr.fill.fore_color.rgb=bg; cr.line.fill.background()
    T(s3, t, x+0.25, y+0.15, 5.6, 0.4, sz=14, bold=True, color=tc)
    T(s3, c, x+0.25, y+0.6, 5.6, 1.0, sz=12, color=cc)

# ──────────────────────────── SLIDE 4: CRM 数据转移 ────────────────────────────
s4 = prs.slides.add_slide(BLANK)
s4.background.fill.solid(); s4.background.fill.fore_color.rgb = LIGHT
TOP(s4, "02  CRM 数据转移技术", "已验证", GREEN)
R(s4, 0.5, 1.2, 12.33, 0.65, RGBColor(0x27,0x5A,0x3E))
T(s4, "关键发现：ECC CRM 是 Vue SPA，禁止使用 JS .click()，必须用 CDP 原生鼠标事件", 
  0.75, 1.2, 12.0, 0.65, sz=14, bold=True, color=RGBColor(0xAD,0xFF,0xCF))
steps=[
    ("1","搜索学员","右上角搜索框\n输入学员ID\n等待1-2秒下拉",TEAL),
    ("2","进入详情","点击学员\n信息行\n进入详情页",BLUE),
    ("3","点击转移CC","详情页右侧\n跟进人板块\n[转移CC]按钮",ACCENT),
    ("4","选择顾问","级联选择器\n输入顾问名\n点击搜索建议项",PURPLE),
    ("5","确认","点击右下角\n绿色[确认]\n完成转移",GREEN),
]
for i,(n,t,d,color) in enumerate(steps):
    x=0.5+i*2.45
    circle=s4.shapes.add_shape(MSO_SHAPE.OVAL,Inches(x+0.7),Inches(2.1),Inches(0.7),Inches(0.7))
    circle.fill.solid(); circle.fill.fore_color.rgb=color; circle.line.fill.background()
    T(s4, n, x+0.7, 2.1, 0.7, 0.7, sz=22, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    cs=s4.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(2.95),Inches(2.15),Inches(1.9))
    cs.fill.solid(); cs.fill.fore_color.rgb=WHITE; cs.line.fill.background()
    T(s4, t, x, 3.02, 2.15, 0.45, sz=14, bold=True, color=color, align=PP_ALIGN.CENTER)
    T(s4, d, x+0.1, 3.45, 1.95, 1.3, sz=11, color=TMID, align=PP_ALIGN.CENTER)
    if i<4: T(s4, ">", x+2.08, 3.15, 0.4, 0.5, sz=22, color=ACCENT, align=PP_ALIGN.CENTER)
code_card=s4.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(0.5),Inches(5.05),Inches(12.33),Inches(2.1))
code_card.fill.solid(); code_card.fill.fore_color.rgb=BG_DARK; code_card.line.fill.background()
R(s4, 0.5, 5.05, 0.12, 2.1, TEAL)
T(s4, "CDP 原生鼠标事件（唯一有效方案）", 0.8, 5.12, 11.8, 0.45, sz=14, bold=True, color=TEAL)
code_data=[
    ('cdp.send( "Input.dispatchMouseEvent", {"type": "mouseMoved",   "x": x, "y": y})',TEAL),
    ('cdp.send( "Input.dispatchMouseEvent", {"type": "mousePressed",  "x": x, "y": y, "button": "left", "clickCount": 1})',ACCENT),
    ('cdp.send( "Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y})',GREEN),
]
for i,(line,color) in enumerate(code_data):
    T(s4, line, 0.8, 5.6+i*0.45, 11.8, 0.4, sz=12, color=color, font="Consolas")

# ──────────────────────────── SLIDE 5: 业绩汇报自动化 ────────────────────────────
s5 = prs.slides.add_slide(BLANK)
s5.background.fill.solid(); s5.background.fill.fore_color.rgb = LIGHT
TOP(s5, "03  业绩汇报自动化", "今日新建", ACCENT)
card5l=s5.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(0.5),Inches(1.25),Inches(5.8),Inches(5.9))
card5l.fill.solid(); card5l.fill.fore_color.rgb=WHITE; card5l.line.fill.background()
R(s5, 0.5, 1.25, 0.12, 5.9, ACCENT)
T(s5, "performance-report Skill", 0.8, 1.35, 5.3, 0.5, sz=17, bold=True, color=ACCENT)
T(s5, "港澳CC每日业绩汇报 · 专属自动化技能", 0.8, 1.85, 5.3, 0.4, sz=12, color=TMID)
GRID_BULLETS(s5, 0.8, 2.35, [
    ("读取Excel数据","自动读取桌面「益智业绩表.xlsx」2026年5月sheet"),
    ("基线自动计算","根据当日日期查基线表，计算今日需完成GMV"),
    ("提取三组数据","整体GMV / 02组GMV / 03组GMV 进度与差距"),
    ("落后CC识别","找出达成率低于当日基线的CC名单"),
    ("钉钉推送","生成格式化消息，一键发送到港澳5月马到成功群"),
], ACCENT)
R(s5, 0.8, 5.55, 5.3, 1.45, BG_DARK)
T(s5, "消息格式预览", 0.95, 5.6, 5.0, 0.35, sz=10, bold=True, color=ACCENT)
T(s5, '📊 港澳CC每日业绩汇报\n🎯 今日基线：26%\n💰 整体今日需完成：38,409\n⚠️ 落后CC：赵广柱 / 敏玲 / ...', 0.95, 5.92, 5.0, 1.0, sz=10.5, color=WHITE, font="Consolas")
# 右侧：定时任务
card5r=s5.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(6.6),Inches(1.25),Inches(6.1),Inches(2.5))
card5r.fill.solid(); card5r.fill.fore_color.rgb=WHITE; card5r.line.fill.background()
R(s5, 6.6, 1.25, 0.12, 2.5, GREEN)
T(s5, "定时任务 ClawX_DailyReport", 6.85, 1.35, 5.7, 0.5, sz=15, bold=True, color=GREEN)
for i,(k,v) in enumerate([("执行时间","每天 10:30  自动推送群里"),("触发方式","Windows 计划任务（每日定时）"),("目标群","港澳5月马到成功群"),("数据源","桌面 益智业绩表.xlsx")]):
    T(s5, k+":", 6.85, 1.9+i*0.45, 1.5, 0.4, sz=12, bold=True, color=TDARK)
    T(s5, v, 8.35, 1.9+i*0.45, 4.2, 0.4, sz=12, color=TMID)
# 基线表
card5rb=s5.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(6.6),Inches(3.9),Inches(6.1),Inches(3.25))
card5rb.fill.solid(); card5rb.fill.fore_color.rgb=WHITE; card5rb.line.fill.background()
R(s5, 6.6, 3.9, 0.12, 3.25, TEAL)
T(s5, "5月基线表（自动计算依据）", 6.85, 3.98, 5.7, 0.45, sz=14, bold=True, color=TEAL)
hdr=["日期","1日","3日","5日","7日","10日","15日","20日","25日","31日"]
val=["基线","0%","2%","6%","12%","26%","38%","54%","74%","100%"]
tbl=s5.shapes.add_table(2,10,Inches(6.7),Inches(4.5),Inches(5.9),Inches(0.9)).table
for ci,cw in enumerate([0.6,0.55,0.55,0.55,0.55,0.55,0.55,0.55,0.55,0.8]):
    tbl.columns[ci].width=Inches(cw)
for ri,row_data in enumerate([hdr,val]):
    for ci,ct in enumerate(row_data):
        cell=tbl.cell(ri,ci); cell.text=ct
        p=cell.text_frame.paragraphs[0]; p.font.size=Pt(10); p.alignment=PP_ALIGN.CENTER
        if ri==0:
            p.font.bold=True; p.font.color.rgb=WHITE
            cell.fill.solid(); cell.fill.fore_color.rgb=BG_DARK
        else:
            p.font.color.rgb=TDARK
            cell.fill.solid(); cell.fill.fore_color.rgb=LIGHT
T(s5, "今日日期 → 查表取基线 → 计算需完成GMV → 发送群里", 6.85, 5.55, 5.7, 0.5, sz=11, italic=True, color=TMID)

# ──────────────────────────── SLIDE 6: CC深服 & 配额报表 ────────────────────────────
s6 = prs.slides.add_slide(BLANK)
s6.background.fill.solid(); s6.background.fill.fore_color.rgb = LIGHT
TOP(s6, "04  CC深服注册 & 配额报表")
card6l=s6.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(0.5),Inches(1.25),Inches(6.1),Inches(5.9))
card6l.fill.solid(); card6l.fill.fore_color.rgb=WHITE; card6l.line.fill.background()
R(s6, 0.5, 1.25, 0.12, 5.9, BLUE)
T(s6, "CC深服注册自动化", 0.8, 1.35, 5.5, 0.5, sz=18, bold=True, color=BLUE)
T(s6, "接收「A:号码  B:区号」格式，两步完成注册", 0.8, 1.85, 5.5, 0.4, sz=12, color=TMID)
reg_steps=[
    ("Step 1","打开 bizcenter → 用户查询 → 输入电话 → 找到10位平台用户ID",BLUE),
    ("Step 2","写入飞书表格（BCgDsFcoRh4G76tvx7zcFg4kn7W）→ 自动携带邀请链接",PURPLE),
    ("Step 3","打开注册页（带invite_userID）→ CDP点击红色按钮 → 填电话 → 提交",GREEN),
]
for i,(step,d,color) in enumerate(reg_steps):
    yy=2.4+i*1.4
    R(s6, 0.8, yy, 1.1, 0.42, color)
    T(s6, step, 0.8, yy, 1.1, 0.42, sz=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    T(s6, d, 2.0, yy, 4.4, 0.9, sz=12, color=TDARK)
R(s6, 0.8, 5.55, 5.5, 1.4, RGBColor(0xE8,0xF4,0xFD))
T(s6, "Edge调试端口:9222  |  Playwright CDP  |  飞书Sheet API  |  禁止JS .click()", 0.95, 5.6, 5.2, 1.3, sz=11, color=TDARK)
card6r=s6.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(6.9),Inches(1.25),Inches(5.9),Inches(5.9))
card6r.fill.solid(); card6r.fill.fore_color.rgb=WHITE; card6r.line.fill.background()
R(s6, 6.9, 1.25, 0.12, 5.9, PURPLE)
T(s6, "港澳CC配额报表", 7.2, 1.35, 5.4, 0.5, sz=18, bold=True, color=PURPLE)
T(s6, "触发词：「发配额报表」「分渠道配额」", 7.2, 1.85, 5.4, 0.4, sz=12, color=TMID)
quota=[
    ("📥","读取邮件","腾讯企业邮箱 wangzengzeng@hltn.com，下载ZIP附件"),
    ("📂","解压解析","解压后读取 Excel，按02组/03组过滤"),
    ("📊","生成图表","按转化率降序排列，渲染PNG高清图"),
    ("📤","发送私聊","通过钉钉发送PNG到用户私聊（dingtalk）"),
]
for i,(icon,t,d) in enumerate(quota):
    yy=2.4+i*1.1
    R(s6, 7.2, yy, 0.55, 0.55, BG_DARK)
    T(s6, icon, 7.2, yy, 0.55, 0.55, sz=18, align=PP_ALIGN.CENTER)
    T(s6, t, 7.85, yy, 1.0, 0.35, sz=13, bold=True, color=TDARK)
    T(s6, d, 7.85, yy+0.32, 4.8, 0.6, sz=11, color=TMID)
R(s6, 7.2, 5.55, 5.4, 1.4, RGBColor(0xF4,0xED,0xFD))
T(s6, "脚本：daily_task/generate_final_charts.py\n报表类型：KOL / 海外投放（含对应群组标识过滤）", 7.35, 5.6, 5.1, 1.3, sz=11, color=PURPLE)

# ──────────────────────────── SLIDE 7: 总结 ────────────────────────────
s7 = prs.slides.add_slide(BLANK)
s7.background.fill.solid(); s7.background.fill.fore_color.rgb = BG_DARK
R(s7, 0, 0, 0.16, 7.5, ACCENT)
R(s7, 0.16, 0, 0.04, 7.5, TEAL)
R(s7, 9.5, 4.5, 4.5, 3.5, CARD)
s7.shapes[-1].line.fill.background()
T(s7, "学习总结 & 后续方向", 0.5, 0.4, 10, 1.0, sz=40, bold=True, color=WHITE, font="Arial Black")
R(s7, 0.5, 1.3, 3.5, 0.06, ACCENT)
T(s7, "SUMMARY & NEXT STEPS", 0.5, 1.45, 8, 0.5, sz=14, color=TLITE)
# 左
cl=s7.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(0.5),Inches(2.1),Inches(5.5),Inches(5.0))
cl.fill.solid(); cl.fill.fore_color.rgb=CARD; cl.line.fill.background()
R(s7, 0.5, 2.1, 0.12, 5.0, GREEN)
T(s7, "已掌握技能  ✓", 0.8, 2.2, 5.0, 0.55, sz=18, bold=True, color=GREEN)
for i,m in enumerate([
    "港澳销售FAQ完整话术（课前/课中/课后）",
    "CRM CDP自动化（已验证可成功转移）",
    "业绩汇报定时任务（ClawX_DailyReport）",
    "CC深服注册流程（两步完成）",
    "配额报表生成发送（邮件→图表→PNG）",
    "performance-report Skill（今日新建）",
]):
    T(s7, "✓  "+m, 0.8, 2.85+i*0.58, 5.0, 0.5, sz=13, color=WHITE)
# 右
cr=s7.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(6.5),Inches(2.1),Inches(6.3),Inches(5.0))
cr.fill.solid(); cr.fill.fore_color.rgb=CARD; cr.line.fill.background()
R(s7, 6.5, 2.1, 0.12, 5.0, ACCENT)
T(s7, "后续学习方向  →", 6.8, 2.2, 5.8, 0.55, sz=18, bold=True, color=ACCENT)
for i,f in enumerate([
    "Excel数据实时读取（文件监控 → 触发汇报）",
    "钉钉富文本消息卡片（更精美排版）",
    "CRM更多功能自动化（搜索、筛选、导出）",
    "飞书多维表格深度集成",
    "数据验证机制（发出前自动核对）",
]):
    T(s7, "→  "+f, 6.8, 2.85+i*0.58, 5.8, 0.5, sz=13, color=WHITE)

# ──────────────────────────── 保存 ────────────────────────────
out = "C:/Users/wangzengzeng/Desktop/ClawX_学习进度汇报v2.pptx"
prs.save(out)
print("Saved:", out)
