import urllib.request, json, sys
sys.stdout.reconfigure(encoding='utf-8')

WEBHOOK = 'https://oapi.dingtalk.com/robot/send?access_token=71a5c6b8211e2d91fb88f21fd30f2e3854563c264e379c9a989a4c3b31b09'

msg = """港澳CC每日业绩汇报 2026年05月11日 11:21
今日基线：26%
整体今日需完成：1,328,818
港澳进度：单量86/341=25.2% | GMV 444,382/1,773,200=25.1%
【02组】主管：@陈嘉辉 当前进度：24.1% | 今日需完成：777,815
落后CC：金雅/礼萍/罗特/金定/子龙/敏玲
【03组】主管：@周春华 当前进度：26.4% | 今日需完成：551,003
落后CC：景驰/吉柚/陈迪鑫/家欣/振成
一起冲单！加油！"""

payload = json.dumps({'msgtype': 'text', 'text': {'content': msg}}).encode('utf-8')
req = urllib.request.Request(WEBHOOK, data=payload, headers={'Content-Type': 'application/json'})
with urllib.request.urlopen(req) as resp:
    result = json.loads(resp.read())
    print(f'发送结果: {result}')
