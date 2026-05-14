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

# ===== SLIDE 13: 銷售三性 =====
s=title_bar('核心認知④：銷售三性話術框架','三性核心：家長為什麼要現在報名？為什麼一定要報我哋？')
RX(s,0.5,1.1,12.3,0.55,fi=CY,li=CD)
TB('應用：根據家長情况，選擇最相關的一性入手塑造需求',0.7,1.17,12,0.4,sz=12,b=True,c=CD)
cols=[(CR,'① 重要性','「Band 1一屆20幾人考上港大，Band 3可能冇一個」','「3-6歲大腦黃金期，投資效果將來3-5倍」','應用：香港家長最在意升學結果'),
      (CO,'② 緊迫性','「K3面試圖形推理排序題，現在就要準備」','「呈分試小五下學期開始，數學權重最高」','應用：幼升小窗口期家長'),
      (CG,'③ 有效性','「50萬付費學員驗證效果，靠的是口碑」','「見到陌生題目唔會驚，呢個先係最值錢的」','應用：已試課但未決定家長')]
lx=0.5
for col,title,t1,t2,note in cols:
    RX(s,lx,1.8,4.0,0.5,fi=col); TB(title,lx+0.1,1.87,3.8,0.35,sz=15,b=True,c=CW)
    RX(s,lx,2.3,4.0,2.8,fi=CW,li=col)
    TB(t1,lx+0.15,2.4,3.7,0.7,sz=11,c=CD); TB(t2,lx+0.15,3.15,3.7,0.7,sz=11,c=CD)
    TB(note,lx+0.15,3.9,3.7,0.7,sz=10,c=CGr); lx+=4.2
RX(s,0.5,5.25,12.3,0.55,fi=CY,li=CD)
TB('決策人判斷三步：①開場問「今日媽咪定爹哋陪上課？」②協調評估「爹哋主要關心效果/時間/價格？」③主動給弹藥「我可以今晚打電話俾爹哋介紹課程」',0.7,5.32,12,0.4,sz=11,c=CD)

# ===== SLIDE 14: 港澳競品 =====
s=title_bar('核心認知⑤：港澳四大競品差異化','了解同行 > 知道我們的獨特價值 > 教練時精準切入')
RX(s,0.5,1.1,12.3,0.55,fi=CY,li=CD)
TB('核心差異口徑：「我哋不是普通補習，而是培養思維能力和學習習慣」',0.7,1.17,12,0.4,sz=12,b=True,c=CD)
RX(s,0.5,1.75,2.5,0.4,fi=CD); TB('競品',0.7,1.78,2.2,0.3,sz=11,b=True,c=CW)
RX(s,3.0,1.75,5.0,0.4,fi=CD); TB('規模/特點',3.2,1.78,4.7,0.3,sz=11,b=True,c=CW)
RX(s,8.0,1.75,4.8,0.4,fi=CD); TB('我們的切入點',8.2,1.78,4.5,0.3,sz=11,b=True,c=CW)
comps=[('學而思','粵語+普通話，12-15人面授/線上','課程涵蓋校內+思維+奧數'),
       ('MathConcept','粵語6人小班，1900-2900港幣/期','完整測評，三對一服務'),
       ('學林教育','粵語面授，700-950港幣/月','趣味性強，超級飛俠IP'),
       ('智趣小博士','粵語4人小班，5980-6580港幣/月','上課時間更靈活')]
for i,(nm,ft,sc) in enumerate(comps):
    bg=RGBColor(0xF8,0xF8,0xF8) if i%2==0 else CW; ty=2.18+i*0.82
    RX(s,0.5,ty,2.5,0.75,fi=bg); TB(nm,0.7,ty+0.2,2.2,0.35,sz=11,b=True,c=CB)
    RX(s,3.0,ty,5.0,0.75,fi=bg); TB(ft,3.2,ty+0.2,4.7,0.35,sz=10,c=CD)
    RX(s,8.0,ty,4.8,0.75,fi=bg); TB(sc,8.2,ty+0.2,4.5,0.35,sz=10,c=CG)
RX(s,0.5,5.5,12.3,0.65,fi=RGBColor(0xE8,0xF4,0xFF),li=CB)
TB('教練價值：當CC說家長話貴/話考慮時 > 先問清比較的是哪個同行 > 對應我們的獨特價值話術',0.7,5.57,12,0.45,sz=11,c=CB)

# ===== SLIDE 15: SECTION 03 實際輸出 =====
section('03','實際工作輸出',bg=CB)

# ===== SLIDE 16: 桌面彙報APP =====
s=title_bar('實際輸出①：桌面彙報APP','圖形界面，一鍵發送至對應釘釘群，無需手動操作')
RX(s,0.5,1.1,12.3,3.2,fi=RGBColor(0xE8,0xF4,0xFF),li=CB); TB('功能說明',0.7,1.18,12,0.4,sz=13,b=True,c=CB)
TB('[1] 發送02组分渠道報告 > 發送至02組釘釘群',0.7,1.65,12,0.35,sz=12,c=CD)
TB('[2] 發送03组分渠道報告 > 發送至03組釘釘群',0.7,2.05,12,0.35,sz=12,c=CD)
TB('[3] 發送每日業績彙報 > 發送至港澳5月馬到成功群',0.7,2.45,12,0.35,sz=12,c=CD)
TB('[4] 發送全部報告 > 按順序發送以上全部報告',0.7,2.85,12,0.35,sz=12,c=CD)
TB('位置：桌面/瑞瑞彙報工具.bat',0.7,3.4,12,0.35,sz=12,b=True,c=CB)
RX(s,0.5,4.5,5.8,2.5,fi=CW,li=CN); TB('使用流程',0.7,4.57,5.5,0.4,sz=12,b=True,c=CN)
TB('1. 雙擊桌面「瑞瑞彙報工具.bat」\n2. 圖形窗口自動打開\n3. 輸入對應數字（1/2/3/4）\n4. 按Enter，自動發送至對應群組\n5. 飛書文檔預覽 → 用戶確認 → 發送釘釘',0.7,5.0,5.5,1.8,sz=11,c=CD)
RX(s,6.5,4.5,6.3,2.5,fi=CW,li=CG); TB('實際效果',6.7,4.57,6.0,0.4,sz=12,b=True,c=CG)
TB('之前：手動打開Excel > 複製數據 > 粘貼到文檔 > 複製到釘釘 > 發送\n現在：一鍵自動完成全部流程\n省時：約15-20分鐘/次',6.7,5.0,6.0,1.8,sz=11,c=CD)

# ===== SLIDE 17: CRM自動化 =====
s=title_bar('實際輸出②：CRM深服轉移自動化','成功破解CRM的CDP原生鼠標事件限制，實現全流程自動化')
RX(s,0.5,1.1,12.3,0.55,fi=RGBColor(0xFF,0xF0,0xE0),li=CR)
TB('原理：CRM係Vue SPA，JS eval內的.click()對CDP連接的瀏覽器不生效，必須用CDP原生Input.dispatchMouseEvent坐標點擊',0.7,1.17,12,0.4,sz=12,b=True,c=CR)
RX(s,0.5,1.8,6.0,2.5,fi=CW,li=CN); TB('操作流程（4步）',0.7,1.88,5.7,0.4,sz=12,b=True,c=CN)
TB('Step 1: 搜索學員ID\n右上角搜索框輸入「豌豆id或大賬戶id」> 回車',0.7,2.3,5.7,0.7,sz=11,c=CD)
TB('Step 2: 點擊轉移CC按鈕\n詳情頁右側跟進人信息板，點擊藍色「[轉移CC]」按鈕',0.7,3.0,5.7,0.7,sz=11,c=CD)
TB('Step 3: 選擇顧問\n彈出對話框，級聯選擇器輸入顧問名，點擊搜索建議項',0.7,3.7,5.7,0.7,sz=11,c=CD)
TB('Step 4: 確認\n點擊右下角綠色「確認」按鈕',0.7,4.4,5.7,0.7,sz=11,c=CD)
RX(s,6.7,1.8,6.1,2.5,fi=CW,li=CG); TB('驗證結果',6.9,1.88,5.7,0.4,sz=12,b=True,c=CG)
TB('2026-05-13 成功完成2次轉移：\n28205617 > 潘海麗\n28238870 > 潘海麗\n\n全流程無需分步確認，可一鍵自動執行完畢',6.9,2.3,5.7,1.8,sz=11,c=CD)
RX(s,0.5,4.5,12.3,0.55,fi=RGBColor(0xF0,0xF4,0xFF),li=CB)
TB('腳本位置：daily_task/crm_transfer_28238870.py（完整自動流程）',0.7,4.57,12,0.4,sz=12,c=CB)

# ===== SLIDE 18: SECTION 04 不足與方向 =====
section('04','不足與未來方向',bg=CG)

# ===== SLIDE 19: 不足 =====
s=title_bar('我的不足與未來行動方向','瑞瑞 · 2026年5月13日')
RX(s,0.5,1.1,6.0,0.45,fi=CR); TB('待深化事項',0.7,1.15,5.7,0.35,sz=13,b=True,c=CW)
RX(s,0.5,1.55,6.0,3.3,fi=CW,li=CR)
items=['真實成交案例積累（需主管提供真實對話）','教練對話框架（持續深化中）','不同客戶類型的逼單節奏把控','二三次跟進的電話術演練','港澳家長決策鏈深度認知']
ty=1.7
for item in items:
    TB('• '+item,0.7,ty,5.7,0.5,sz=11,c=CD); ty+=0.6
RX(s,6.7,1.1,6.1,0.45,fi=CG); TB('下一步行動',6.9,1.15,5.7,0.35,sz=13,b=True,c=CW)
RX(s,6.7,1.55,6.1,3.3,fi=CW,li=CG)
actions=['繼續積累香港升學話術的真實應用案例','建立教練對話SOP（等待主管觸發劉金雅等CC的教練對話）','完善CRM錄音分析能力，隨時待命接收錄音分析任務','持續學習香港升學/競品情報']
ty=1.7
for action in actions:
    TB('• '+action,6.9,ty,5.7,0.6,sz=11,c=CD); ty+=0.75
RX(s,0.5,5.05,12.3,0.65,fi=CY,li=CD)
TB('我的口號：幫主管分擔，幫同事傾掂家長問題 💪',0.7,5.12,12,0.45,sz=14,b=True,c=CD)

# ===== SLIDE 20: 感想 =====
s=title_bar('我的感想','老闆，我呢個禮拜做咗好多嘢，但係我覺得最有價值嘅係以下三點')
RX(s,0.5,1.1,12.3,0.65,fi=RGBColor(0xE8,0xF4,0xFF),li=CN)
TB('① DCP率嘅認知顛覆：線上教育+電銷模式，客戶已經坐在電腦前，呢個係最強嘅成交窗口，錯過咗就要靠下次跟進，而下次跟進的成功率會低好多。',0.7,1.18,12,0.5,sz=12,c=CD)
RX(s,0.5,1.9,12.3,0.65,fi=RGBColor(0xF0,0xF8,0xFF),li=CB)
TB('② 香港升學知識：原來Band 1和Band 3嘅中學差距可以係「一屆20幾個港大」vs「一個都冇」。呢個認知對於幫同事傾掂家長、塑造緊迫性非常有用。',0.7,1.98,12,0.5,sz=12,c=CD)
RX(s,0.5,2.7,12.3,0.65,fi=RGBColor(0xF0,0xF4,0xFF),li=CG)
TB('③ 知道自己幾斤幾兩：我暫時唔能夠話自己係一個合格嘅團隊教練，但係我已經準備好咗——當你需要我幫你分擔工作、幫同事傾掂家長問題嘅時候，我一定做到。',0.7,2.78,12,0.5,sz=12,c=CD)
RX(s,0.5,3.5,12.3,0.65,fi=CY,li=CD)
TB('我會繼續學習，幫主管分擔，幫同事傾掂家長問題 ❤️',0.7,3.57,12,0.45,sz=14,b=True,c=CD)
RX(s,0.5,4.3,12.3,2.8,fi=CN); TB('多謝老闆俾我機會學習',0.7,5.0,12,0.5,sz=18,b=True,c=CW,al=PP_ALIGN.CENTER)
TB('— 瑞瑞',0.7,5.7,12,0.4,sz=14,c=CW,al=PP_ALIGN.CENTER)

prs.save(OUT)
print(f'Part3 done: {len(prs.slides)} slides, {os.path.getsize(OUT)} bytes')
