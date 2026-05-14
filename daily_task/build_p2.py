#!/usr/bin/env python3
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
OUT = r'C:\Users\wangzengzeng\Desktop\瑞瑞本週學習彙報_新.pptx'
prs = Presentation(OUT)
bl = prs.slide_layouts[6]
CN=RGBColor(0x17,0x3D,0x6E); CO=RGBColor(0xF5,0x7C,0x00)
CW=RGBColor(0xFF,0xFF,0xFF); CB=RGBColor(0x2E,0x6D,0xB4)
CG=RGBColor(0x10,0xB9,0x81); CR=RGBColor(0xEF,0x44,0x44)
CD=RGBColor(0x1F,0x29,0x37); CGr=RGBColor(0x5A,0x67,0x7A)
CP=RGBColor(0x8B,0x5C,0xF6); CTe=RGBColor(0x0F,0x9B,0x8A)
CY=RGBColor(0xFF,0xD0,0x00)

def RX(sh,l,t,w,h,fi=None,li=None):
    s=sh.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    if fi: s.fill.solid(); s.fill.fore_color.rgb=fi
    else: s.fill.background()
    if li: s.line.color.rgb=li; s.line.width=Pt(1)
    else: s.line.fill.background()

def TB(tx,l,t,w,h,sz=12,b=False,c=None,al=PP_ALIGN.LEFT,sl=None):
    if c is None: c=CD
    if sl is None: sl=prs.slides[-1]
    tb=sl.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=al
    r=p.add_run(); r.text=tx; r.font.size=Pt(sz); r.font.bold=b; r.font.color.rgb=c

def new_slide():
    prs.slides.add_slide(bl)
    return prs.slides[-1]

def title_bar(txt,sub=None):
    s=new_slide()
    RX(s,0,0,13.33,7.5,fi=CW); RX(s,0,0,13.33,0.08,fi=CN)
    TB(txt,0.5,0.2,12.5,0.7,sz=22,b=True,c=CN)
    if sub: TB(sub,0.5,0.72,12.5,0.35,sz=11,c=CGr)
    return s

def section(num,txt,bg=None):
    if bg is None: bg=CO
    s=new_slide(); RX(s,0,0,13.33,7.5,fi=bg)
    TB(num,0.8,1.5,4,3,sz=140,b=True,c=CW); TB(txt,0.8,4.5,11,1.2,sz=36,b=True,c=CW)

# ===== SLIDE 6: cc-register =====
s=title_bar('cc-register · CC深服注冊（三步流程）','觸發：用户發「注冊CC深服+A+B」格式，自動完成全部流程')
steps=[('第一步','查平台用戶ID','CRM > 用戶管理 > 用戶查詢 > 輸入手機 > 獲取10位ID',CN),
       ('第二步','填飛書表格','寫入A列平台ID > B列自動生成連結 > =號後為大用戶ID',CB),
       ('第三步','完成深服注冊','打開連結 > 填入手機驗證 > 完成注冊',CTe)]
lx=0.5
for st,title,desc,col in steps:
    RX(s,lx,1.1,4.0,0.45,fi=col); TB(st,lx+0.1,1.15,3.8,0.35,sz=14,b=True,c=CW)
    RX(s,lx,1.55,4.0,1.6,fi=CW,li=col); TB(title,lx+0.15,1.65,3.7,0.4,sz=13,b=True,c=CD); TB(desc,lx+0.15,2.1,3.7,0.9,sz=11,c=CGr); lx+=4.2
RX(s,0.5,3.35,12.3,0.6,fi=RGBColor(0xFF,0xF0,0xE0),li=CR)
TB('CDP必須用原生鼠標事件！JS click() 無效！',0.7,3.42,12,0.45,sz=13,b=True,c=CR)
RX(s,0.5,4.1,12.3,2.8,fi=RGBColor(0xF0,0xF4,0xFF),li=CB)
TB('實際成功記錄：2026-05-13 成功完成2次轉移（28205617 > 潘海麗 / 28238870 > 潘海麗）',0.7,4.2,12,0.4,sz=12,b=True,c=CB)
TB('驗證結果：全流程無需分步確認，可一鍵自動執行完畢',0.7,4.7,12,0.4,sz=11,c=CD)
TB('原理：CRM係Vue SPA，JS eval內的.click()對CDP連接的瀏覽器不生效，必須用CDP原生Input.dispatchMouseEvent坐標點擊',0.7,5.15,12,0.8,sz=10,c=CGr)

# ===== SLIDE 7: daily-report =====
s=title_bar('daily-report · 核心公式與數據來源','每日上午10:30自動發送釘釘群（需手動觸發桌面彙報APP）')
RX(s,0.5,1.1,12.3,1.0,fi=RGBColor(0xE8,0xF4,0xFF),li=CN)
TB('GMV公式（最重要！！）',0.7,1.15,12,0.4,sz=13,b=True,c=CN)
TB('今日需完成 = 當月GMV目標 x 基線% - 已完成GMV    （唔係目標 - 已完成！）',0.7,1.55,12,0.5,sz=13,b=True,c=CR)
RX(s,0.5,2.25,5.8,2.4,fi=CW,li=CN); TB('基線表（5月）',0.7,2.32,5.5,0.35,sz=12,b=True,c=CN)
TB('1日=0% / 5日=6% / 10日=26% / 13日=32%\n15日=38% / 20日=54% / 25日=74% / 31日=100%',0.7,2.7,5.5,0.8,sz=10,c=CD)
TB('例：目標100萬，已完成30萬，5月13日基線32%\n今日需 = 100萬x32% - 30萬 = 2萬',0.7,3.5,5.5,0.9,sz=10,c=CGr)
RX(s,6.5,2.25,6.3,2.4,fi=CW,li=CB); TB('GMV目標（參考）',6.7,2.32,6.0,0.35,sz=12,b=True,c=CB)
TB('港澳整體：1,773,200\n02組：1,024,400\n03組：748,800',6.7,2.7,6.0,1.2,sz=11,c=CD)
TB('落後判定：當月單量達成率 < 30%',6.7,3.9,6.0,0.5,sz=11,b=True,c=CR)
RX(s,0.5,4.85,12.3,0.55,fi=RGBColor(0xFF,0xF0,0xE0),li=CR)
TB('常見錯誤：寫成「目標 - 已完成」 > 正確：「目標x基線% - 已完成」',0.7,4.93,12,0.4,sz=12,b=True,c=CR)
RX(s,0.5,5.55,12.3,1.6,fi=CW,li=CTe); TB('實際輸出：桌面彙報APP',0.7,5.62,12,0.4,sz=12,b=True,c=CTe)
TB('位置：桌面/瑞瑞彙報工具.bat | 功能：[1]02組報告 [2]03組報告 [3]每日業績 [4]全部報告',0.7,6.05,12,0.9,sz=11,c=CD)

# ===== SLIDE 8: 通時通次 =====
s=title_bar('tongshi-tongci · 通時通次播報','CRM必須登錄，每次播報前確認數據是否最新')
RX(s,0.5,1.1,6.0,0.45,fi=CN); TB('02組',0.7,1.15,5.7,0.35,sz=13,b=True,c=CW)
RX(s,6.7,1.1,6.1,0.45,fi=CO); TB('03組',6.9,1.15,5.7,0.35,sz=13,b=True,c=CW)
RX(s,0.5,1.55,6.0,2.0,fi=CW,li=CN); RX(s,6.7,1.55,6.1,2.0,fi=CW,li=CO)
TB('撥打均值: XX次',0.7,1.65,5.7,0.3,sz=11,c=CD); TB('通時均值: XX分鐘',0.7,1.95,5.7,0.3,sz=11,c=CD)
TB('低於均值:',0.7,2.3,5.7,0.3,sz=11,c=CR); TB('姓名(XX次/XX分) 向下',0.7,2.6,5.7,0.3,sz=11,c=CD)
TB('撥打均值: XX次',6.9,1.65,5.7,0.3,sz=11,c=CD); TB('通時均值: XX分鐘',6.9,1.95,5.7,0.3,sz=11,c=CD)
TB('低於均值:',6.9,2.3,5.7,0.3,sz=11,c=CR); TB('姓名(XX次/XX分) 向下',6.9,2.6,5.7,0.3,sz=11,c=CD)
RX(s,0.5,3.75,12.3,0.55,fi=RGBColor(0xF0,0xF8,0xFF),li=CB)
TB('CRM必須登錄，每次播報前確認數據是否最新',0.7,3.82,12,0.4,sz=12,c=CB)
RX(s,0.5,4.45,12.3,2.6,fi=CW,li=CG); TB('Quota報表自動化的',0.7,4.52,12,0.4,sz=13,b=True,c=CG)
TB('流程：騰訊企業郵箱 > 搜索「分渠道配額策略」 > 下載ZIP附件 > 解壓 > 生成PNG圖 > 發送至對應釘釘群',0.7,4.95,12,0.4,sz=11,c=CD)
TB('腳本：daily_task/download_zip_v3.py + daily_task/generate_final_charts.py',0.7,5.4,12,0.4,sz=11,c=CGr)
TB('觸發：用戶發「發送Quota報表」',0.7,5.8,12,0.4,sz=11,c=CGr)

# ===== SLIDE 9: SECTION 02 =====
section('02','核心認知升級')

# ===== SLIDE 10: DCP率 =====
s=title_bar('核心認知①：DCP率 = 當場逼單','線上教育+電銷模式，客戶已坐在電腦前——呢個時間冇逼單 = 跟進失敗')
RX(s,0.5,1.1,5.8,1.3,fi=CR); TB('X 舊認知',0.7,1.18,5.5,0.35,sz=13,b=True,c=CW)
TB('客戶說「考慮下」= 正常，繼續跟進就好了',0.7,1.6,5.5,0.7,sz=12,c=CW)
RX(s,6.5,1.1,6.3,1.3,fi=CG); TB('V 新認知',6.7,1.18,6.0,0.35,sz=13,b=True,c=CW)
TB('客戶已坐在電腦前上完了體驗課，呢個時間冇逼單 = CC的動作問題',6.7,1.6,6.0,0.7,sz=12,c=CW)
RX(s,0.5,2.55,12.3,0.55,fi=CY,li=CD)
TB('兩層問題分開：能力問題（知唔知點逼）x 動作問題（有冇課後10-15分鐘內跟進）',0.7,2.62,12,0.4,sz=12,b=True,c=CD)
RX(s,0.5,3.25,12.3,2.1,fi=CW,li=CN); TB('我的行動',0.7,3.32,12,0.4,sz=13,b=True,c=CN)
TB('① 建立SOP機制（課後10分鐘必跟進）\n② 1對1陪訪練單（主管陪練逼單動作）\n③ 識別劉金雅GMV=0的根因（能力問題 vs 動作問題）',0.7,3.75,12,1.4,sz=12,c=CD)
RX(s,0.5,5.5,12.3,1.6,fi=RGBColor(0xE8,0xF4,0xFF),li=CB); TB('教練價值',0.7,5.57,12,0.4,sz=12,b=True,c=CB)
TB('DCP=0%唔係家長問題，是SOP問題。余子龍TMK首撥間隔0.99h係標杆參考。',0.7,6.0,12,0.9,sz=12,c=CD)

# ===== SLIDE 11: 報價策略 =====
s=title_bar('核心認知②：分渠道分客戶報價策略','不是所有客戶都用同一套報價——要分渠道、分客戶類型')
RX(s,0.5,1.1,6.0,0.45,fi=CN); TB('分渠道策略',0.7,1.15,5.7,0.35,sz=13,b=True,c=CW)
RX(s,0.5,1.55,6.0,2.4,fi=CW,li=CN)
ch_data=[('主投+轉介紹','直接給大課包（13888/8888）'),('輔投(聊感好)','只發大課包'),('輔投(聊感一般)','三個方案都發'),('港澳台(一週一次)','三方案全發')]
ty=1.65
for ch,st in ch_data:
    TB(ch,0.7,ty,2.2,0.35,sz=11,b=True,c=CN); TB(st,2.9,ty,3.5,0.35,sz=11,c=CD); ty+=0.55
RX(s,6.7,1.1,6.1,0.45,fi=CO); TB('分客戶策略',6.9,1.15,5.7,0.35,sz=13,b=True,c=CW)
RX(s,6.7,1.55,6.1,2.4,fi=CW,li=CO)
cl_data=[('A類(高意向)','直接推大課包'),('B類(糾結價格)','兩方案對比側重性價比'),('C類(一週一次)','三個方案全發')]
ty=1.65
for cl,st in cl_data:
    TB(cl,6.9,ty,2.3,0.35,sz=11,b=True,c=CO); TB(st,9.3,ty,3.4,0.35,sz=11,c=CD); ty+=0.55
RX(s,0.5,4.15,12.3,0.6,fi=CY,li=CD)
TB('核心原則：報價前必須先鋪墊活動力度，讓家長知道「為什麼非得今天報名」',0.7,4.22,12,0.4,sz=12,b=True,c=CD)
RX(s,0.5,4.9,12.3,2.2,fi=CW,li=CB); TB('港澳課包參考（所有課包均享：8節專注力集訓營 + 10節STEAM雙師課 + 趣味口語課）',0.7,4.97,12,0.4,sz=11,b=True,c=CB)
pkgs=[('13888旗艦','普通138+贈20+打卡77=總158課時'),('8888主流','普通80+贈8+打卡41=總88課時'),('5888入門','普通48+贈5+打卡25=總53課時')]
lx=0.7
for name,desc in pkgs:
    TB(name,lx,5.4,2.0,0.35,sz=12,b=True,c=CN); TB(desc,lx,5.8,3.8,0.5,sz=10,c=CD); lx+=4.1

# ===== SLIDE 12: 香港升學 =====
s=title_bar('核心認知③：香港升學 x 課程對照','家長高頻問題：「你哋同學校學的一樣嗎？」')
RX(s,0.5,1.1,12.3,0.65,fi=RGBColor(0xE8,0xF4,0xFF),li=CB)
TB('標準答法：「我哋的課程同香港學校同步，但更系統、更超前。學校教什麼我哋都有，而且我哋教的是方法，不只是計算。」',0.7,1.18,12,0.5,sz=12,c=CD)
RX(s,0.5,1.9,3.0,0.4,fi=CD); TB('香港年級',0.7,1.94,2.7,0.3,sz=11,b=True,c=CW)
RX(s,3.5,1.9,2.5,0.4,fi=CD); TB('對應豌豆',3.7,1.94,2.2,0.3,sz=11,b=True,c=CW)
RX(s,6.0,1.9,3.5,0.4,fi=CD); TB('香港學校內容',6.2,1.94,3.2,0.3,sz=11,b=True,c=CW)
RX(s,9.5,1.9,3.3,0.4,fi=CD); TB('豌豆領先點',9.7,1.94,3.0,0.3,sz=11,b=True,c=CW)
rows=[('K1-K2','S1-S2','10以內數認知','更系統有推理維度'),('K3','S2-S3','20以內數感','超前1年'),('P1','S3-S4','10-100計算/破十法','超前1年學方法'),('P2','S5-S6','乘除法分數','超前有奧數維度'),('P3+','S7-S9','備考呈分試/港澳盃','奧數面試備考')]
for i,(hk,wz,hk_c,wz_a) in enumerate(rows):
    bg=RGBColor(0xF0,0xF4,0xFF) if i%2==0 else CW; ty=2.32+i*0.72
    RX(s,0.5,ty,3.0,0.68,fi=bg); TB(hk,0.7,ty+0.17,2.7,0.35,sz=11,c=CD)
    RX(s,3.5,ty,2.5,0.68,fi=bg); TB(wz,3.7,ty+0.17,2.2,0.35,sz=11,b=True,c=CB)
    RX(s,6.0,ty,3.5,0.68,fi=bg); TB(hk_c,6.2,ty+0.17,3.2,0.35,sz=10,c=CD)
    RX(s,9.5,ty,3.3,0.68,fi=bg); TB(wz_a,9.7,ty+0.17,3.0,0.35,sz=10,c=CG)
RX(s,0.5,6.0,12.3,0.65,fi=CY,li=CD)
TB('教練價值：判斷家長需求層次 > 對應課程推薦 > 精準逼單位點 > 提升DCP率',0.7,6.07,12,0.45,sz=12,b=True,c=CD)

prs.save(OUT)
print(f'Part2 done: {len(prs.slides)} slides, {os.path.getsize(OUT)} bytes')
