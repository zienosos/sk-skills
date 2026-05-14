# -*- coding: utf-8 -*-
"""
发送每日业绩汇报到钉钉群
"""
from datetime import datetime
import subprocess
import sys

# Add the workspace to path
sys.path.insert(0, r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink")

from daily_report_final import generate_report

def main():
    # Generate the report
    message = generate_report()
    
    # The group ID for "港澳5月马到成功群" - NEED TO GET FROM USER
    # Placeholder - will be replaced
    group_id = "GROUP_ID_PLACEHOLDER"
    
    # Print the message for debugging
    print(f"Message to send:\n{message}")
    
    # Return the message so the caller can send it
    return message

if __name__ == "__main__":
    main()
