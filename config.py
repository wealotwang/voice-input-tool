"""
配置管理模块
用于保存和读取用户配置
"""
import json
import os
from pathlib import Path


class Config:
    """配置管理类"""

    DEFAULT_CONFIG = {
        'hotkey': '<ctrl>+<shift>+v',
        'language': 'zh-CN',  # 默认中文
        'engine': 'google',    # 默认使用 Google (在线，高准确度)
        'theme': 'light'
    }

    def __init__(self, config_file='config.json'):
        """初始化配置管理器

        Args:
            config_file: 配置文件路径
        """
        self.config_file = Path(config_file)
        self.config = self.load()

    def load(self):
        """加载配置文件

        Returns:
            dict: 配置字典
        """
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                # 合并默认配置，确保所有键都存在
                return {**self.DEFAULT_CONFIG, **config}
            except Exception as e:
                print(f"加载配置文件失败: {e}")
                return self.DEFAULT_CONFIG.copy()
        else:
            return self.DEFAULT_CONFIG.copy()

    def save(self):
        """保存配置到文件"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"保存配置文件失败: {e}")

    def get(self, key, default=None):
        """获取配置项

        Args:
            key: 配置项键名
            default: 默认值

        Returns:
            配置项的值
        """
        return self.config.get(key, default)

    def set(self, key, value):
        """设置配置项

        Args:
            key: 配置项键名
            value: 配置项值
        """
        self.config[key] = value
        self.save()
