"""
全局热键管理模块
使用 pynput 监听全局热键
"""
from pynput import keyboard


class HotkeyManager:
    """热键管理器类"""

    def __init__(self, callback, hotkey='<ctrl>+<shift>+v'):
        """初始化热键管理器

        Args:
            callback: 热键触发时的回调函数
            hotkey: 热键组合（默认 Ctrl+Shift+V）
        """
        self.callback = callback
        self.hotkey = hotkey
        self.listener = None
        self._running = False

    def start(self):
        """启动全局热键监听"""
        if self._running:
            return

        self._running = True

        try:
            # 创建全局热键监听器
            self.listener = keyboard.GlobalHotKeys({
                self.hotkey: self.callback
            })
            self.listener.start()
            print(f"热键监听已启动: {self.hotkey}")
        except Exception as e:
            print(f"启动热键监听失败: {e}")
            self._running = False

    def stop(self):
        """停止热键监听"""
        if self.listener:
            self.listener.stop()
            self._running = False
            print("热键监听已停止")

    def change_hotkey(self, new_hotkey):
        """更改热键

        Args:
            new_hotkey: 新的热键组合
        """
        was_running = self._running

        # 停止当前监听
        if was_running:
            self.stop()

        # 更新热键
        self.hotkey = new_hotkey

        # 重新启动
        if was_running:
            self.start()
