# -*- coding: utf-8 -*-
"""
ClawX AI 学习进度汇报 PPT 生成脚本
使用 python-pptx 直接生成
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
import os, sys
sys.stdout.reconfigure(encoding='utf-8')

# 配色
DARK_BG   = RGBColor(0x0F, 0x27, 0x44)
PRIMARY   = RGBColor(0x1E, 0x3A, 0x5F)
ACCENT    = RGBColor(0xF5, 0xA6, 0x23)
LIGHT_BG  = RGBColor(0xF7, 0xF9, 0xFC)
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
TEXT      = RGBColor(0x2C, 0x3E, 0x50)
TEXT_LIGHT= RGBColor(0x7F, 0x8C, 0x9A)
HIGHLIGHT = RGBColor(0xE8, 0xF4, 0xFD)
SUCCESS   = RGBColor(0x27, 0xAE, 0x60)
DIVIDER   = RGBColor(0xD4, 0xE6, 0xF1)
BLUE2     = RGBColor(0x29, 0x80, 0xB9)
PURPLE    = RGBColor(0x8E, 0x44, 0xAD)

prs = Presentation()
prs.slide_width  = Inches(10)
prs.slide_height = Inches(5.625)

BLANK_LAYOUT = prs.slide_layouts[6]  # blank

def add_rect(slide, x, y, w, h, fill_color=None, line_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.line.fill.background()
    if fill_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
    else:
        shape.fill.background()
    if line_color:
        shape.line.color.rgb = line_color
    else:
        shape.line.fill.background()
    return shape

def add_text(slide, text, x, y, w, h, size=12, bold=False, color=TEXT, align=PP_ALIGN.LEFT, valign=None, italic=False, font_name="Arial"):
    txBox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.italic = italic
    run.font.name = font_name
    return txBox

def add_image(slide, path, x, y, w, h):
    slide.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))

def add_card(slide, x, y, w, h, shadow=True):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.fill.background()
    return shape

def add_left_accent(slide, x, y, h, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(0.08), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()

def header_bar(slide, title, badge_text=None, badge_color=ACCENT):
    add_rect(slide, 0, 0, 10, 0.9, fill_color=DARK_BG)
    add_text(slide, title, 0.5, 0, 7.5, 0.9, size=26, bold=True, color=WHITE, valign="middle")
    if badge_text:
        add_rect(slide, 8.2, 0.22, 1.4, 0.45, fill_color=badge_color)
        add_text(slide, badge_text, 8.2, 0.22, 1.4, 0.45, size=12, bold=True, color=DARK_BG, align=PP_ALIGN.CENTER, valign="middle")

# ============================================================
# SLIDE 1: 封面
# ============================================================
s1 = prs.slides.add_slide(BLANK_LAYOUT)
s1.background.fill.solid()
s1.background.fill.fore_color.rgb = DARK_BG

add_rect(s1, 0, 0, 0.12, 5.625, fill_color=ACCENT)
add_rect(s1, 6.5, -0.5, 4.5, 3,   fill_color=RGBColor(0xF5, 0xA6, 0x23) if False else None)
# 装饰块（半透明效果用叠加模拟）
for xi, yi, wi, hi, alpha in [(6.5,-0.5,4.5,3,15),(7.5,0,3.5,2.5,10)]:
    r = add_rect(s1, xi, yi, wi, hi)
    r.fill.solid()
    r.fill.fore_color.rgb = ACCENT

# 头像
av_path = "C:/Users/wangzengzeng/.openclaw/workspace-vipthink/avatar.jpg"
add_image(s1, av_path, 0.6, 1.6, 1.1, 1.1)
add_rect(s1, 0.6, 2.8, 1.1, 0.32, fill_color=ACCENT)
add_text(s1, "ClawX", 0.6, 2.8, 1.1, 0.32, size=10, bold=True, color=DARK_BG, align=PP_ALIGN.CENTER, valign="middle")

add_text(s1, "ClawX AI", 2.0, 1.3, 7.5, 0.9, size=52, bold=True, color=WHITE, font_name="Arial Black")
add_text(s1, "学习进度汇报", 2.0, 2.15, 7.5, 0.65, size=32, color=ACCENT)
add_text(s1, "2026年5月10日  ·  港澳CC团队工作辅助AI", 2.0, 2.9, 7.5, 0.4, size=14, color=TEXT_LIGHT)
add_rect(s1, 2.0, 3.5, 3.0, 0.03, fill_color=ACCENT)
add_text(s1, "基于 OpenClaw + MiniMax M2.7 模型驱动", 2.0, 3.7, 7.5, 0.35, size=12, italic=True, color=TEXT_LIGHT)

# ============================================================
# SLIDE 2: 目录
# ============================================================
s2 = prs.slides.add_slide(BLANK_LAYOUT)
s2.background.fill.solid()
s2.background.fill.fore_color.rgb = LIGHT_BG
header_bar(s2, "学习概览")

add_rect(s2, 0.5, 1.2, 0.06, 0.5, fill_color=ACCENT)
add_text(s2, "这周我主要学习了以下技能", 0.7, 1.2, 8, 0.5, size=16, color=TEXT, valign="middle")

toc = [
    ("01", "港澳销售FAQ Skill",    "销售话术工具箱 · 异议处理 · 本地化语境"),
    ("02", "CRM 数据转移技术",      "CDP原生鼠标事件 · Vue SPA自动化 · 坐标点击"),
    ("03", "业绩汇报自动化",        "Excel读取 · 钉钉推送 · 每日定时播报"),
    ("04", "CC深服注册自动化",      "两步完成深服注册 · 飞书表格写入"),
    ("05", "配额报表生成",          "邮件ZIP下载 · 图表渲染 · 自动化流程"),
    ("06", "performance-report Skill", "新建专属技能 · 文件监控 · 定时任务"),
]
for i, (num, title, desc) in enumerate(toc):
    row = i // 2
    col = i % 2
    x = 0.5 + col * 4.7
    y = 1.9 + row * 1.15
    add_card(s2, x, y, 4.4, 0.95)
    add_text(s2, num, x+0.15, y, 0.55, 0.95, size=22, bold=True, color=ACCENT, valign="middle")
    add_rect(s2, x+0.75, y+0.2, 0.025, 0.55, fill_color=DIVIDER)
    add_text(s2, title, x+0.9, y+0.12, 3.3, 0.38, size=13, bold=True, color=TEXT)
    add_text(s2, desc,  x+0.9, y+0.50, 3.3, 0.35, size=10, color=TEXT_LIGHT)

# ============================================================
# SLIDE 3: 港澳销售FAQ
# ============================================================
s3 = prs.slides.add_slide(BLANK_LAYOUT)
s3.background.fill.solid()
s3.background.fill.fore_color.rgb = LIGHT_BG
header_bar(s3, "01  港澳销售FAQ Skill", "已掌握", ACCENT)

add_card(s3, 0.5, 1.1, 4.5, 4.2)
add_left_accent(s3, 0.5, 1.1, 4.2, ACCENT)
add_text(s3, "销售话术工具箱", 0.75, 1.25, 4.0, 0.45, size=16, bold=True, color=PRIMARY)
bullets3 = [
    "课前预期管理 - 约课 + 挖需 SOP",
    "香港本地化语境 - 呈分试 / 幼升小 / 叩门",
    "高频异议处理 - 贵 / 考虑 / 等小朋友",
    "逼单关单技巧 - 制造紧迫感",
    "付费后跟进 - 一带N转介绍 SOP",
    "S1-S9课程体系 · 对标香港学制",
]
for i, b in enumerate(bullets3):
    add_text(s3, "• " + b, 0.75, 1.75 + i*0.4, 4.0, 0.38, size=12, color=TEXT)

cards3 = [
    ("核心问题",   "「要不要报？」「多少钱？」「有没有效果？」", True),
    ("本地化痛点", "呈分试、幼升小、华夏杯、奥数、直资私立",    False),
    ("三性塑造",   "重要性 · 紧迫性 · 必要性",                 False),
]
for i, (t, c, primary_card) in enumerate(cards3):
    y = 1.1 + i * 1.35
    fill = PRIMARY if primary_card else WHITE
    add_card(s3, 5.2, y, 4.3, 1.15)
    # 覆盖填充
    shape = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.2), Inches(y), Inches(4.3), Inches(1.15))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.fill.background()
    txt_color = ACCENT if primary_card else PRIMARY
    add_text(s3, t, 5.4, y+0.1,  4.0, 0.35, size=12, bold=True, color=txt_color)
    add_text(s3, c, 5.4, y+0.48, 4.0, 0.55, size=11, color=WHITE if primary_card else TEXT)

add_rect(s3, 0.5, 4.65, 9.0, 0.7, fill_color=HIGHLIGHT)
add_text(s3, "技能位置: skills/sales-faq/SKILL.md  |  触发词：港澳销售 / FAQ / 异议处理", 0.7, 4.65, 8.6, 0.7, size=11, color=PRIMARY, valign="middle")

# ============================================================
# SLIDE 4: CRM 数据转移
# ============================================================
s4 = prs.slides.add_slide(BLANK_LAYOUT)
s4.background.fill.solid()
s4.background.fill.fore_color.rgb = LIGHT_BG
header_bar(s4, "02  CRM 数据转移技术", "已验证", SUCCESS)

add_rect(s4, 0.5, 1.05, 9.0, 0.6, fill_color=PRIMARY)
add_text(s4, "关键发现：ECC CRM 是 Vue SPA，不能用 JS .click()，必须用 CDP 原生鼠标事件", 0.7, 1.05, 8.6, 0.6, size=13, bold=True, color=WHITE, valign="middle")

steps = [
    ("1", "搜索学员", "右上角搜索框输入ID\n等待1-2秒下拉"),
    ("2", "进入详情", "点击学员信息行\n进入详情页"),
    ("3", "点击转移CC", "详情页右侧\n[转移CC]按钮"),
    ("4", "选择顾问", "级联选择器输入\n点击搜索建议"),
    ("5", "确认",    "点击右下角\n绿色确认"),
]
for i, (n, t, d) in enumerate(steps):
    x = 0.5 + i * 1.85
    # 圆形
    shape = s4.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x+0.55), Inches(1.8), Inches(0.55), Inches(0.55))
    shape.fill.solid()
    shape.fill.fore_color.rgb = ACCENT
    shape.line.fill.background()
    add_text(s4, n, x+0.55, 1.8, 0.55, 0.55, size=16, bold=True, color=DARK_BG, align=PP_ALIGN.CENTER, valign="middle")
    # 卡片
    add_card(s4, x, 2.45, 1.7, 1.3)
    add_text(s4, t, x, 2.52, 1.7, 0.35, size=12, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    add_text(s4, d, x+0.1, 2.88, 1.5, 0.75, size=9, color=TEXT, align=PP_ALIGN.CENTER)
    if i < len(steps)-1:
        add_text(s4, "->", x+1.62, 2.9, 0.3, 0.4, size=16, color=ACCENT, align=PP_ALIGN.CENTER, valign="middle")

# 代码框
add_card(s4, 0.5, 3.95, 9.0, 1.4)
add_left_accent(s4, 0.5, 3.95, 1.4, ACCENT)
add_text(s4, "CDP 原生鼠标事件核心代码", 0.75, 4.05, 8.5, 0.38, size=13, bold=True, color=PRIMARY)
code_lines = [
    "cdp.send( \"Input.dispatchMouseEvent\", {\"type\": \"mouseMoved\", \"x\": x, \"y\": y})",
    "cdp.send( \"Input.dispatchMouseEvent\", {\"type\": \"mousePressed\", \"x\": x, \"y\": y, \"button\": \"left\", \"clickCount\": 1})",
    "cdp.send( \"Input.dispatchMouseEvent\", {\"type\": \"mouseReleased\", ...})",
]
for j, line in enumerate(code_lines):
    add_text(s4, line, 0.75, 4.45 + j*0.28, 8.5, 0.28, size=9.5, color=TEXT, font_name="Consolas")

# ============================================================
# SLIDE 5: 业绩汇报自动化
# ============================================================
s5 = prs.slides.add_slide(BLANK_LAYOUT)
s5.background.fill.solid()
s5.background.fill.fore_color.rgb = LIGHT_BG
header_bar(s5, "03  业绩汇报自动化", "今日新建", ACCENT)

# 左侧
add_card(s5, 0.5, 1.05, 4.5, 4.3)
add_left_accent(s5, 0.5, 1.05, 4.3, ACCENT)
add_text(s5, "performance-report Skill", 0.75, 1.15, 4.0, 0.4, size=14, bold=True, color=PRIMARY)
bullets5 = [
    "读取桌面「益智业绩表.xlsx」",
    "自动识别 2026年5月 sheet",
    "按日期计算当日基线百分比",
    "提取整体/02组/03组 GMV数据",
    "找出达成率低于基线的落后CC",
    "生成钉钉文本消息并发送",
]
for i, b in enumerate(bullets5):
    add_text(s5, "• " + b, 0.75, 1.6 + i*0.38, 4.0, 0.36, size=12, color=TEXT)

add_rect(s5, 0.75, 3.85, 4.0, 1.35, fill_color=DARK_BG)
add_text(s5, "消息格式预览", 0.9, 3.93, 3.7, 0.28, size=9, bold=True, color=ACCENT)
msg_lines = ["📊 港澳CC每日业绩汇报", "🎯 今日基线：26%", "💰 整体今日需完成：38,409", "⚠️ 落后CC：赵广柱 / 敏玲 / ..."]
for j, line in enumerate(msg_lines):
    add_text(s5, line, 0.9, 4.22 + j*0.26, 3.7, 0.25, size=9, color=WHITE, font_name="Consolas")

# 右侧：定时任务
add_card(s5, 5.2, 1.05, 4.3, 1.8)
add_left_accent(s5, 5.2, 1.05, 1.8, SUCCESS)
add_text(s5, "定时任务", 5.45, 1.15, 3.9, 0.35, size=13, bold=True, color=SUCCESS)
task_lines = [
    ("任务名:", "ClawX_DailyReport"),
    ("时间:", "每天 10:30"),
    ("方式:", "Windows 计划任务"),
    ("目标:", "港澳5月马到成功群"),
]
for j, (label, val) in enumerate(task_lines):
    add_text(s5, label, 5.45, 1.55 + j*0.27, 0.8, 0.26, size=11, bold=True, color=TEXT)
    add_text(s5, val, 6.25, 1.55 + j*0.27, 2.9, 0.26, size=11, color=TEXT)

# 基线表
add_card(s5, 5.2, 3.0, 4.3, 2.35)
add_left_accent(s5, 5.2, 3.0, 2.35, PRIMARY)
add_text(s5, "5月基线表（自动计算依据）", 5.45, 3.08, 3.9, 0.35, size=12, bold=True, color=PRIMARY)
table_data = [
    ["日期", "1日", "5日", "10日", "15日", "20日", "25日", "31日"],
    ["基线", "0%",  "6%",  "26%", "38%", "54%", "74%", "100%"],
]
tbl_rows = []
for ri, row in enumerate(table_data):
    tbl_row = []
    for ci, cell in enumerate(row):
        tbl_row.append(cell)
    tbl_rows.append(tbl_row)

table = s5.shapes.add_table(2, 8, Inches(5.3), Inches(3.5), Inches(4.0), Inches(0.8)).table
col_widths = [0.55, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]
for ci, cw in enumerate(col_widths):
    table.columns[ci].width = Inches(cw)
for ri, row in enumerate(tbl_rows):
    for ci, cell_text in enumerate(row):
        cell = table.cell(ri, ci)
        cell.text = cell_text
        para = cell.text_frame.paragraphs[0]
        para.font.size = Pt(9)
        para.alignment = PP_ALIGN.CENTER
        if ri == 0:
            para.font.bold = True
            para.font.color.rgb = WHITE if ci == 0 else TEXT
            cell.fill.solid()
            cell.fill.fore_color.rgb = PRIMARY if ci == 0 else HIGHLIGHT
        else:
            para.font.color.rgb = TEXT
            cell.fill.solid()
            cell.fill.fore_color.rgb = LIGHT_BG

add_text(s5, "今日日期 -> 查表取基线 -> 计算今日需完成 GMV", 5.45, 4.45, 3.9, 0.7, size=10, italic=True, color=TEXT_LIGHT)

# ============================================================
# SLIDE 6: CC深服 & 配额报表
# ============================================================
s6 = prs.slides.add_slide(BLANK_LAYOUT)
s6.background.fill.solid()
s6.background.fill.fore_color.rgb = LIGHT_BG
header_bar(s6, "04  CC深服注册 & 配额报表")

# 左
add_card(s6, 0.5, 1.05, 4.5, 4.3)
add_left_accent(s6, 0.5, 1.05, 4.3, BLUE2)
add_text(s6, "CC深服注册自动化", 0.75, 1.15, 4.0, 0.4, size=14, bold=True, color=BLUE2)
bullets6a = [
    "接收格式：A:号码  B:区号",
    "Step1: bizcenter -> 用户查询 -> 找平台用户ID",
    "Step2: 写入飞书表格（自动携带邀请链接）",
    "Step3: 打开注册页 -> CDP点击红色按钮 -> 填电话 -> 提交",
    "同样必须用 CDP 原生事件，不能用 JS .click()",
]
for i, b in enumerate(bullets6a):
    add_text(s6, "• " + b, 0.75, 1.65 + i*0.42, 4.0, 0.4, size=11, color=TEXT)
add_rect(s6, 0.75, 4.15, 4.0, 1.0, fill_color=HIGHLIGHT)
add_text(s6, "Edge调试端口 9222  |  Playwright  |  飞书Sheet API  |  CDP原生事件", 0.9, 4.15, 3.7, 1.0, size=10, color=PRIMARY, valign="middle")

# 右
add_card(s6, 5.2, 1.05, 4.3, 4.3)
add_left_accent(s6, 5.2, 1.05, 4.3, PURPLE)
add_text(s6, "港澳CC配额报表", 5.45, 1.15, 3.9, 0.4, size=14, bold=True, color=PURPLE)
bullets6b = [
    "触发词：发配额报表 / 分渠道配额",
    "读取腾讯企业邮箱（wangzengzeng@hltn.com）",
    "下载ZIP附件，解压获取Excel",
    "KOL报表：含「港澳_港澳CC01组」",
    "海外投放报表：含「港澳CC组」",
    "按02组/03组过滤数据",
    "生成PNG图表（按转化率降序）",
    "发送到用户私聊（dingtalk）",
]
for i, b in enumerate(bullets6b):
    add_text(s6, "• " + b, 5.45, 1.65 + i*0.37, 3.9, 0.35, size=10.5, color=TEXT)
add_rect(s6, 5.45, 4.6, 3.9, 0.55, fill_color=HIGHLIGHT)
add_text(s6, "脚本：daily_task/generate_final_charts.py", 5.6, 4.6, 3.6, 0.55, size=10, color=PRIMARY, valign="middle")

# ============================================================
# SLIDE 7: 总结
# ============================================================
s7 = prs.slides.add_slide(BLANK_LAYOUT)
s7.background.fill.solid()
s7.background.fill.fore_color.rgb = DARK_BG

add_rect(s7, 0, 0, 0.12, 5.625, fill_color=ACCENT)
add_rect(s7, 8.0, 4.0, 2.5, 2.0)
s7.shapes[-1].fill.solid()
s7.shapes[-1].fill.fore_color.rgb = ACCENT
s7.shapes[-1].line.fill.background()

add_text(s7, "学习总结 & 后续方向", 0.6, 0.4, 8, 0.7, size=32, bold=True, color=WHITE, font_name="Arial Black")
add_rect(s7, 0.6, 1.05, 2.0, 0.04, fill_color=ACCENT)

# 左：已掌握
shape_l = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1.3), Inches(4.3), Inches(3.6))
shape_l.fill.solid()
shape_l.fill.fore_color.rgb = RGBColor(0x1E, 0x3A, 0x5F)
shape_l.line.fill.background()

add_text(s7, "已掌握技能", 0.7, 1.4, 4.0, 0.45, size=15, bold=True, color=ACCENT)
mastered = [
    "港澳销售FAQ完整话术",
    "CRM CDP自动化（已验证成功）",
    "业绩汇报定时任务",
    "CC深服注册流程",
    "配额报表生成发送",
    "performance-report 新建技能",
]
for i, m in enumerate(mastered):
    add_text(s7, "[+] " + m, 0.7, 1.9 + i*0.42, 4.0, 0.4, size=12, color=WHITE)

# 右：后续方向
shape_r = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.2), Inches(1.3), Inches(4.3), Inches(3.6))
shape_r.fill.solid()
shape_r.fill.fore_color.rgb = RGBColor(0x1E, 0x3A, 0x5F)
shape_r.line.fill.background()

add_text(s7, "后续学习方向", 5.4, 1.4, 4.0, 0.45, size=15, bold=True, color=ACCENT)
future = [
    "Excel数据实时读取（文件监控 -> 触发汇报）",
    "钉钉富文本消息卡片（更精美排版）",
    "CRM更多功能自动化（搜索、筛选、导出）",
    "飞书多维表格深度集成",
    "数据验证机制（发出前自动核对）",
]
for i, f_item in enumerate(future):
    add_text(s7, "[>] " + f_item, 5.4, 1.9 + i*0.42, 4.0, 0.4, size=12, color=WHITE)

# ============================================================
# 保存
# ============================================================
output_path = "C:/Users/wangzengzeng/Desktop/ClawX_学习进度汇报.pptx"
prs.save(output_path)
print("PPT saved to:", output_path)
