#!/usr/bin/env python3
"""
瑞瑞汇报桌面APP v1.0
双击此文件打开汇报工具窗口
"""
import os, sys, subprocess
try:
    import tkinter as tk
    from tkinter import messagebox
except ImportError:
    print("[ERROR] 需要tkinter，請安裝python3-tk")
    input("按回車退出...")
    sys.exit(1)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

class ReportApp:
    def __init__(self, root):
        self.root = root
        self.root.title("瑞瑞汇报工具 v1.0")
        self.root.geometry("500x420")
        self.root.resizable(False, False)
        self.setup_ui()

    def setup_ui(self):
        title = tk.Label(self.root, text="瑞瑞汇报工具", font=("Microsoft YaHei", 20, "bold"), fg="#1F73B9")
        title.pack(pady=18)
        subtitle = tk.Label(self.root, text="港澳CC业绩汇报发送器", font=("Microsoft YaHei", 10), fg="#888")
        subtitle.pack()

        frame = tk.Frame(self.root)
        frame.pack(pady=25, fill="x", padx=45)

        buttons = [
            ("📊 发送 02组分渠道报告", "report_cc02.py", "02组报告"),
            ("📊 发送 03组分渠道报告", "report_cc03.py", "03组报告"),
            ("📈 发送 每日业绩汇报(马到成功群)", "send_to_dingtalk.py", "每日汇报"),
        ]

        for text, script, label in buttons:
            btn = tk.Button(
                frame, text=text, font=("Microsoft YaHei", 12),
                command=lambda s=script, l=label: self.run_script(s, l),
                height=2, cursor="hand2",
                bg="#1F73B9", fg="white", relief="flat"
            )
            btn.pack(fill="x", pady=6)

        self.status = tk.Label(self.root, text="就绪 - 双击运行", font=("Microsoft YaHei", 9), fg="#888")
        self.status.pack(side="bottom", pady=12)

    def run_script(self, script_name, label):
        script_path = os.path.join(SCRIPT_DIR, script_name)
        if not os.path.exists(script_path):
            messagebox.showerror("错误", f"找不到脚本: {script_name}")
            return
        self.status.config(text=f"正在执行 {label}...")
        self.root.update()
        try:
            result = subprocess.run(
                [sys.executable, script_path],
                cwd=SCRIPT_DIR,
                capture_output=True, text=True, timeout=120
            )
            out = result.stdout.strip()
            err = result.stderr.strip()
            if result.returncode == 0:
                messagebox.showinfo("完成", f"✓ {label} 执行完成")
                self.status.config(text=f"✓ {label} 完成")
            else:
                err_msg = err[:300] if err else "未知错误"
                # 显示脚本输出中的错误
                if out and 'error' in out.lower():
                    err_msg = out[:300]
                messagebox.showwarning("注意", f"{label} 有提示:\n{err_msg[:200]}")
                self.status.config(text=f"⚠ {label} 有提示")
        except subprocess.TimeoutExpired:
            messagebox.showerror("超时", "脚本执行超时（2分钟）")
            self.status.config(text="执行超时")
        except Exception as e:
            messagebox.showerror("错误", str(e))
            self.status.config(text=f"错误: {e}")

def main():
    root = tk.Tk()
    app = ReportApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
