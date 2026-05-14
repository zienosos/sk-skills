import json
import urllib.request
import urllib.parse
import base64
import os
import hashlib

# DingTalk webhook
DINGTALK_WEBHOOK = "https://oapi.dingtalk.com/robot/send?access_token=592d6fb54a8d0f9499694e5e2c1d5403b22266a3df4e97d11e604b15114e3eb2"

def send_text_to_dingtalk(text):
    """发送文字消息"""
    data = {
        "msgtype": "text",
        "text": {"content": text}
    }
    req = urllib.request.Request(
        DINGTALK_WEBHOOK,
        data=json.dumps(data).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            result = json.loads(response.read().decode('utf-8'))
            return result.get('errcode') == 0
    except Exception as e:
        print(f"发送文字失败: {e}")
        return False

def send_image_to_dingtalk(img_path):
    """发送图片消息 - 通过上传获取media_id"""
    if not os.path.exists(img_path):
        print(f"图片不存在: {img_path}")
        return False
    
    with open(img_path, 'rb') as f:
        img_data = f.read()
    
    # 上传图片到钉钉媒体接口
    # 注意：这里需要access_token，实际使用时需要获取
    # 钉钉机器人上传媒体文件限制：最大20MB
    
    # 方法：通过markdown格式插入图片（如果支持）
    # 或者直接发送文件
    
    # 尝试使用文件消息
    filename = os.path.basename(img_path)
    
    # 构造multipart form data
    boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'
    
    with open(img_path, 'rb') as f:
        img_data = f.read()
    
    # 文件消息的data
    data = {
        "msgtype": "file",
        "file": {
            "media_id": "not_available_without_upload_api"
        }
    }
    
    print(f"图片大小: {len(img_data)} bytes")
    print("钉钉机器人API不支持直接发送图片，需要使用其他方式")
    return False

# 测试
img_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output\海外投放_final.png"

# 发送文字
result = send_text_to_dingtalk("两位主管大人，这是今天的例子等级表。")
print(f"文字发送结果: {result}")

# 图片无法通过机器人API直接发送
print("\n注意: 钉钉机器人API对图片大小有限制(约20KB)，大图需要通过其他方式发送")
print("建议：使用定时任务生成图片后，通过其他方式发送")
