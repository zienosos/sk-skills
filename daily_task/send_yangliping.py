# -*- coding: utf-8 -*-
import requests
import json

url = 'https://oapi.dingtalk.com/robot/send?access_token=f82e421d2a6c26e551b00bd54aff4a4049d0ba7b8b8f1415e45e47c7937e869b'

payload = {
    "msgtype": "text",
    "text": {
        "content": "🌟 楊禮萍開單恭喜！恭喜恭喜！🎉\n\n萍妹犀利喎，今日繼續發力，愈戰愈勇！💪💪"
    }
}

headers = {'Content-Type': 'application/json'}

try:
    response = requests.post(url, json=payload, headers=headers)
    print('Status:', response.status_code)
    print('Response:', response.text)
except Exception as e:
    print('Error:', str(e))
