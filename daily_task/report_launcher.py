#!/usr/bin/env python3
"""
瑞瑞汇报启动器（命令行版）
"""
import sys, os, subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

SCRIPTS = {
    '1': ('report_cc02.py',       '02组分渠道报告'),
    '2': ('report_cc03.py',       '03组分渠道报告'),
    '3': ('send_to_dingtalk.py',  '每日业绩汇报(马到成功群)'),
}

def menu():
    print("=" * 45)
    print("  瑞瑞汇报工具（命令行版）v1.0")
    print("=" * 45)
    print()
    for k, (_, label) in SCRIPTS.items():
        print(f"  [{k}] 发送 {label}")
    print()
    print("  [Q] 退出")
    print()

def run_script(script_name, label):
    script_path = os.path.join(SCRIPT_DIR, script_name)
    if not os.path.exists(script_path):
        print(f"[ERROR] 找不到: {script_path}")
        return False
    print(f">>> 执行: {label}")
    result = subprocess.run([sys.executable, script_path], cwd=SCRIPT_DIR)
    return result.returncode == 0

def main():
    while True:
        menu()
        choice = input("请选择: ").strip().lower()
        if choice == 'q':
            print("再见!")
            break
        if choice in SCRIPTS:
            script, label = SCRIPTS[choice]
            success = run_script(script, label)
            print("完成!" if success else "失败!")
        else:
            print("无效选择")
        print()

if __name__ == '__main__':
    main()
