#!/usr/bin/env python3
"""
语音输入工具 - 主程序入口
一个跨平台的本地语音输入工具，支持离线语音识别和自动输入
"""
import sys
import threading
from speech_recognizer import SpeechRecognizer
from keyboard_controller import KeyboardController
from hotkey_manager import HotkeyManager
from gui import VoiceInputGUI
from config import Config


def main():
    """主函数"""
    print("正在启动语音输入工具...")

    # 初始化配置
    config = Config()
    print(f"配置已加载: 热键 = {config.get('hotkey')}")

    # 初始化各个模块
    try:
        engine = config.get('engine', 'google')
        language = config.get('language', 'zh-CN')
        speech = SpeechRecognizer(engine=engine, language=language)
    except Exception as e:
        print(f"✗ 语音识别器初始化失败: {e}")
        print("\n请确保已安装 PyAudio:")
        print("  macOS: brew install portaudio && pip install pyaudio")
        print("  Linux: sudo apt-get install python3-pyaudio")
        print("  Windows: pip install pyaudio")
        sys.exit(1)

    try:
        keyboard = KeyboardController()
        print("✓ 键盘控制器初始化成功")
    except Exception as e:
        print(f"✗ 键盘控制器初始化失败: {e}")
        sys.exit(1)

    try:
        gui = VoiceInputGUI(speech, keyboard, config)
        print("✓ GUI 界面初始化成功")
    except Exception as e:
        print(f"✗ GUI 界面初始化失败: {e}")
        sys.exit(1)

    # 定义热键回调函数
    def on_hotkey():
        """热键触发时的回调"""
        print("热键被触发")
        gui.trigger_recording()

    # 在后台线程启动热键监听
    try:
        hotkey = HotkeyManager(on_hotkey, config.get('hotkey'))
        hotkey_thread = threading.Thread(target=hotkey.start, daemon=True)
        hotkey_thread.start()
        print(f"✓ 热键监听已启动: {config.get('hotkey')}")
    except Exception as e:
        print(f"⚠ 热键监听启动失败: {e}")
        print("热键功能将不可用，但仍可使用 GUI 按钮")
        print("\n如需使用热键，请授予辅助功能权限:")
        print("  macOS: 系统偏好设置 → 安全性与隐私 → 辅助功能")

    print("\n" + "=" * 50)
    print("语音输入工具已启动!")
    print("=" * 50)
    print(f"识别引擎: {config.get('engine', 'google').upper()}")
    print(f"识别语言: {config.get('language', 'zh-CN')}")
    print(f"快捷键: {config.get('hotkey').replace('<', '').replace('>', '').replace('+', ' + ').upper()}")
    print("使用方法:")
    print("  1. 点击「开始录音」按钮或按下快捷键")
    print("  2. 对着麦克风说话")
    print("  3. 点击「停止录音」或等待自动停止")
    print("  4. 识别的文本将自动输入到光标位置")
    if config.get('engine') == 'google':
        print("\n提示: Google 引擎需要网络连接，但准确度最高")
    print("=" * 50 + "\n")

    # 启动 GUI 主循环（必须在主线程）
    try:
        gui.run()
    except KeyboardInterrupt:
        print("\n正在退出...")
    except Exception as e:
        print(f"程序错误: {e}")
    finally:
        print("已退出")


if __name__ == '__main__':
    main()
