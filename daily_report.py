# -*- coding: utf-8 -*-
from datetime import datetime

def generate_report_message():
    """Generate daily performance report message"""
    today = datetime.now()
    today_str = today.strftime("%Y年%m月%d日")
    
    # Baseline schedule for May
    baseline_cumulative = {
        1: 0, 2: 1, 3: 2, 4: 4, 5: 6, 6: 9, 7: 12, 8: 16, 9: 21, 10: 26,
        11: 29, 12: 30, 13: 32, 14: 34, 15: 38, 16: 43, 17: 48, 18: 51,
        19: 52, 20: 54, 21: 57, 22: 61, 23: 66, 24: 71, 25: 74, 26: 76,
        27: 79, 28: 82, 29: 86, 30: 92, 31: 100
    }
    
    day = min(today.day, 31)
    expected_baseline = baseline_cumulative.get(day, 0)
    
    # Current actual data
    actual_volume_rate = 22.9
    actual_gmv_rate = 23.2
    
    # Monthly targets
    monthly_volume_target = 341
    monthly_gmv_target = 1773200
    current_volume = 78
    current_gmv = 410616
    
    gap = expected_baseline - actual_volume_rate
    
    status = "OK"
    status_msg = ""
    if gap < 0:
        status = "OK"
        status_msg = f"超标完成！领先时间进度 {abs(gap):.1f}%"
    elif gap < 3:
        status = "WARNING"
        status_msg = f"略低于预期，差 {gap:.1f}%，需加快进度"
    else:
        status = "ALERT"
        status_msg = f"落后时间进度 {gap:.1f}%，需加强跟进"
    
    message = f"""[港澳CC每日业绩汇报]
{today_str} | 进度汇报

=====================================
5月整体进度

目标进度: {expected_baseline}%
实际达成: {actual_volume_rate}% (单量) / {actual_gmv_rate}% (GMV)
差距: {gap:+.1f}%

=====================================
今日数据

当月累计单量: {current_volume}单 / {monthly_volume_target}单
当月累计GMV: {current_gmv:,} / {monthly_gmv_target:,}

=====================================
{status}: {status_msg}

@陈嘉辉 @周春华 请知悉"""
    
    return message

if __name__ == "__main__":
    msg = generate_report_message()
    print(msg)
