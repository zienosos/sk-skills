import datetime

def get_baseline_cumulative(day):
    """根據5月日期返回業務基線進度累計（從固定表查詢）"""
    baseline = {
        1:0, 2:1, 3:2, 4:4, 5:6, 6:9, 7:12, 8:16, 9:21, 10:26,
        11:29, 12:30, 13:32, 14:34, 15:38, 16:43, 17:48, 18:51,
        19:52, 20:54, 21:57, 22:61, 23:66, 24:71, 25:74, 26:76,
        27:79, 28:82, 29:86, 30:92, 31:100
    }
    return baseline.get(day, 0)

today = datetime.datetime.now()
day = today.day
baseline = get_baseline_cumulative(day)
print(f'今日({day}日) 基線: {baseline}%')
