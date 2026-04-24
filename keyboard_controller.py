"""
键盘输入控制模块
使用 pynput 模拟键盘输入到光标位置
"""
from pynput.keyboard import Controller


class KeyboardController:
    """键盘控制器类"""

    def __init__(self):
        """初始化键盘控制器"""
        self.keyboard = Controller()

    def type_text(self, text):
        """将文本输入到当前光标位置

        Args:
            text: 要输入的文本
        """
        if text:
            try:
                self.keyboard.type(text)
                return True
            except Exception as e:
                print(f"输入文本失败: {e}")
                return False
        return False
