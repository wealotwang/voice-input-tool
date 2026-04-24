"""
GUI 界面模块
使用 tkinter 实现桌面界面
"""
import tkinter as tk
from tkinter import ttk, messagebox
import threading


class VoiceInputGUI:
    """语音输入工具 GUI 类"""

    def __init__(self, speech_recognizer, keyboard_controller, config):
        """初始化 GUI

        Args:
            speech_recognizer: 语音识别器实例
            keyboard_controller: 键盘控制器实例
            config: 配置管理器实例
        """
        self.speech = speech_recognizer
        self.keyboard = keyboard_controller
        self.config = config

        # 创建主窗口
        self.root = tk.Tk()
        self.root.title("语音输入工具")
        self.root.geometry("400x350")
        self.root.resizable(False, False)

        # 状态标志
        self.is_recording = False

        # 创建界面
        self.create_widgets()

    def create_widgets(self):
        """创建界面组件"""
        # 标题
        title_label = tk.Label(
            self.root,
            text="语音输入工具",
            font=("Arial", 18, "bold")
        )
        title_label.pack(pady=15)

        # 状态显示
        status_frame = tk.Frame(self.root)
        status_frame.pack(pady=10)

        tk.Label(status_frame, text="状态:", font=("Arial", 12)).pack(side=tk.LEFT)
        self.status_label = tk.Label(
            status_frame,
            text="待机",
            font=("Arial", 12, "bold"),
            fg="green"
        )
        self.status_label.pack(side=tk.LEFT, padx=5)

        # 按钮区域
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=15)

        self.start_btn = tk.Button(
            button_frame,
            text="开始录音",
            command=self.start_recording,
            width=12,
            height=2,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 11, "bold"),
            cursor="hand2"
        )
        self.start_btn.pack(side=tk.LEFT, padx=10)

        self.stop_btn = tk.Button(
            button_frame,
            text="停止录音",
            command=self.stop_recording,
            width=12,
            height=2,
            bg="#f44336",
            fg="white",
            font=("Arial", 11, "bold"),
            cursor="hand2",
            state=tk.DISABLED
        )
        self.stop_btn.pack(side=tk.LEFT, padx=10)

        # 识别文本显示区域
        text_frame = tk.Frame(self.root)
        text_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        tk.Label(text_frame, text="识别文本:", font=("Arial", 11)).pack(anchor=tk.W)

        self.text_display = tk.Text(
            text_frame,
            height=6,
            width=45,
            font=("Arial", 10),
            wrap=tk.WORD,
            bg="#f5f5f5"
        )
        self.text_display.pack(fill=tk.BOTH, expand=True, pady=5)

        # 热键显示
        hotkey_frame = tk.Frame(self.root)
        hotkey_frame.pack(pady=10)

        tk.Label(hotkey_frame, text="快捷键:", font=("Arial", 10)).pack(side=tk.LEFT)
        hotkey_text = self.config.get('hotkey', '<ctrl>+<shift>+v')
        hotkey_display = hotkey_text.replace('<', '').replace('>', '').replace('+', ' + ').title()
        tk.Label(
            hotkey_frame,
            text=hotkey_display,
            font=("Arial", 10, "bold"),
            fg="blue"
        ).pack(side=tk.LEFT, padx=5)

    def update_status(self, status, color="green"):
        """更新状态显示

        Args:
            status: 状态文本
            color: 状态颜色
        """
        self.status_label.config(text=status, fg=color)

    def update_text(self, text):
        """更新识别文本显示

        Args:
            text: 识别的文本
        """
        self.text_display.delete(1.0, tk.END)
        self.text_display.insert(1.0, text if text else "")

    def start_recording(self):
        """开始录音"""
        if self.is_recording:
            return

        self.is_recording = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.update_status("准备中...", "orange")

        def status_callback(state):
            """录音状态回调"""
            if state == "adjusting":
                self.update_status("调整中...", "orange")
            elif state == "listening":
                self.update_status("录音中...", "red")
            elif state == "stopped":
                self.process_recognition()
            elif state == "timeout":
                self.update_status("超时", "red")
                self.reset_buttons()
                messagebox.showwarning("超时", "录音超时，请重试")
            elif state == "error":
                self.update_status("错误", "red")
                self.reset_buttons()
                messagebox.showerror("错误", "录音出错，请重试")

        # 开始录音
        self.speech.start_listening(callback=status_callback)

    def stop_recording(self):
        """停止录音"""
        if not self.is_recording:
            return

        self.speech.stop_listening()
        self.update_status("处理中...", "orange")

    def process_recognition(self):
        """处理语音识别"""
        def recognize_thread():
            # 识别语音
            text = self.speech.recognize_speech()

            if text:
                # 更新显示
                self.update_text(text)
                self.update_status("识别成功", "green")

                # 输入到光标位置
                success = self.keyboard.type_text(text)
                if not success:
                    messagebox.showerror("错误", "输入文本失败")
            else:
                self.update_status("识别失败", "red")
                messagebox.showwarning("识别失败", "无法识别语音，请重试")

            self.reset_buttons()

        # 在新线程中处理
        thread = threading.Thread(target=recognize_thread, daemon=True)
        thread.start()

    def reset_buttons(self):
        """重置按钮状态"""
        self.is_recording = False
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.update_status("待机", "green")

    def trigger_recording(self):
        """通过热键触发录音"""
        if not self.is_recording:
            # 模拟点击开始按钮
            self.root.after(0, self.start_recording)

    def run(self):
        """运行 GUI 主循环"""
        self.root.mainloop()

    def close(self):
        """关闭窗口"""
        self.root.quit()
