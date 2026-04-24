# 🎤 Voice Input Tool (语音输入工具)

一个跨平台的本地语音输入工具，支持高精度的中文和英文语音识别，自动输入到光标位置。

[![Python Version](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Windows%20%7C%20Linux-lightgrey.svg)](https://github.com)

## ✨ 特性

- 🌍 **多语言支持**: 中文（普通话/粤语）、英文、日语等
- 🎯 **高识别准确度**: 使用 Google Speech API，识别准确率高
- ⚡ **自动输入**: 识别的文字自动输入到当前活动窗口的光标位置
- 🖥️ **跨平台**: 支持 macOS、Windows、Linux
- 🎨 **简洁 GUI**: 直观的桌面界面，一键开始录音
- ⌨️ **全局热键**: 支持自定义快捷键快速启动（默认 Ctrl+Shift+V）
- 🔒 **隐私保护**: 支持离线引擎（PocketSphinx）
- 💯 **完全免费**: 开源代码，无需付费

## 📸 界面预览

```
┌─────────────────────────────┐
│   语音输入工具               │
├─────────────────────────────┤
│ 状态: 待机                   │
│                             │
│ [开始录音]  [停止录音]       │
│                             │
│ 识别文本:                   │
│ ┌─────────────────────────┐ │
│ │ 你好世界                 │ │
│ │ 今天天气很好              │ │
│ └─────────────────────────┘ │
│                             │
│ 快捷键: Ctrl + Shift + V    │
└─────────────────────────────┘
```

## 🚀 快速开始

### 系统要求

- Python 3.10 或更高版本（推荐 3.12）
- 麦克风
- 网络连接（使用 Google 引擎时）
- 操作系统: macOS / Windows / Linux

### 安装步骤

#### macOS

```bash
# 1. 克隆仓库
git clone https://github.com/YOUR_USERNAME/voice-input-tool.git
cd voice-input-tool

# 2. 安装系统依赖
brew install portaudio flac python@3.12 python-tk@3.12

# 3. 创建虚拟环境
python3.12 -m venv venv
source venv/bin/activate

# 4. 安装 Python 依赖
pip install -r requirements.txt

# 5. 运行程序
./run.sh
```

#### Linux (Ubuntu/Debian)

```bash
# 1. 克隆仓库
git clone https://github.com/YOUR_USERNAME/voice-input-tool.git
cd voice-input-tool

# 2. 安装系统依赖
sudo apt-get update
sudo apt-get install python3 python3-venv python3-pip
sudo apt-get install portaudio19-dev python3-pyaudio
sudo apt-get install flac

# 3. 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 4. 安装 Python 依赖
pip install -r requirements.txt

# 5. 运行程序
./run.sh
```

#### Windows

```bash
# 1. 克隆仓库
git clone https://github.com/YOUR_USERNAME/voice-input-tool.git
cd voice-input-tool

# 2. 创建虚拟环境
python -m venv venv
venv\Scripts\activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 运行程序
python main.py
```

> **Windows 用户注意**: 如果安装 PyAudio 遇到问题，请从 [这里](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) 下载对应版本的 wheel 文件安装。

## 📖 使用说明

### 方式一: 使用 GUI 按钮

1. 启动程序后，会显示一个桌面窗口
2. 点击 **「开始录音」** 按钮
3. 对着麦克风说话（中文或英文）
4. 点击 **「停止录音」** 或等待自动停止
5. 识别的文本会显示在窗口中，并**自动输入到光标位置**

### 方式二: 使用快捷键

1. 按下快捷键 **Ctrl+Shift+V**
2. 对着麦克风说话
3. 程序会自动录音、识别并输入

> **提示**: macOS 用户首次使用热键需要授予辅助功能权限

## ⚙️ 配置说明

程序首次运行会在项目目录生成 `config.json` 配置文件：

```json
{
    "hotkey": "<ctrl>+<shift>+v",
    "language": "zh-CN",
    "engine": "google",
    "theme": "light"
}
```

### 配置项说明

| 配置项 | 说明 | 可选值 |
|--------|------|--------|
| `hotkey` | 全局快捷键 | `<ctrl>+<shift>+<key>` |
| `language` | 识别语言 | `zh-CN` (中文), `en-US` (英文), `zh-HK` (粤语), `ja-JP` (日语) 等 |
| `engine` | 识别引擎 | `google` (在线，高准确度) 或 `sphinx` (离线，仅英文) |
| `theme` | 界面主题 | `light` (待实现) |

### 识别引擎对比

| 引擎 | 优点 | 缺点 | 推荐场景 |
|------|------|------|----------|
| **Google** | ✅ 准确度高<br>✅ 支持多语言<br>✅ 支持中文 | ❌ 需要网络 | 日常使用（推荐） |
| **Sphinx** | ✅ 完全离线<br>✅ 隐私保护 | ❌ 仅支持英文<br>❌ 准确度较低 | 离线环境 |

## 🔧 权限设置

### macOS 辅助功能权限

首次使用热键功能时，需要授予辅助功能权限：

1. 打开「系统设置」→「隐私与安全性」→「辅助功能」
2. 点击左下角的锁图标解锁
3. 点击 + 号，添加「终端」或「Python」
4. 重启程序

### macOS 麦克风权限

首次使用时，系统会自动请求麦克风权限，请点击「允许」。

## 🛠️ 技术栈

- **语音识别**: `SpeechRecognition` + Google Speech API / PocketSphinx
- **键盘模拟**: `pynput`
- **GUI 框架**: `tkinter` (Python 内置)
- **音频录制**: `PyAudio`
- **音频编码**: `FLAC`

## 📋 依赖项

```
SpeechRecognition==3.10.0
PyAudio==0.2.14
pynput==1.7.6
pocketsphinx==5.0.0
```

## 📂 项目结构

```
voice-input-tool/
├── main.py                 # 程序入口
├── gui.py                  # GUI 界面
├── speech_recognizer.py    # 语音识别核心模块
├── keyboard_controller.py  # 键盘输入模拟
├── hotkey_manager.py       # 全局热键管理
├── config.py               # 配置管理
├── requirements.txt        # Python 依赖
├── run.sh                  # 启动脚本 (macOS/Linux)
├── README.md               # 项目说明
├── LICENSE                 # 开源许可证
└── .gitignore              # Git 忽略文件
```

## ⚠️ 常见问题

### 1. PyAudio 安装失败

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Linux:**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
```

**Windows:**
下载预编译的 wheel 文件: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

### 2. 无法识别语音 / 识别准确度低

- 检查麦克风是否正常工作
- 确保网络连接正常（使用 Google 引擎时）
- 尝试在相对安静的环境中使用
- 清晰发音，不要说话太快
- 检查 `config.json` 中的 `language` 设置是否正确

### 3. 热键不工作

- **macOS**: 检查辅助功能权限（系统设置 → 隐私与安全性 → 辅助功能）
- **Linux**: 尝试使用 `sudo` 运行
- **Windows**: 确保程序以管理员身份运行

### 4. FLAC 转换错误

需要安装 FLAC 编码器：

```bash
# macOS
brew install flac

# Linux
sudo apt-get install flac

# Windows
# 从 https://xiph.org/flac/download.html 下载并安装
```

### 5. Python 3.13 兼容性问题

推荐使用 Python 3.12。如果使用 Python 3.13 遇到 `aifc` 或 `distutils` 相关错误：

```bash
# macOS
brew install python@3.12
/opt/homebrew/bin/python3.12 -m venv venv
```

## 🔮 未来计划

- [ ] 支持更多语言（法语、德语、西班牙语等）
- [ ] 支持本地 Whisper 模型（高准确度离线识别）
- [ ] 实时流式识别（边说边输入）
- [ ] 添加历史记录功能
- [ ] 支持自定义词库
- [ ] 打包成独立可执行文件（.app / .exe）
- [ ] 添加系统托盘图标
- [ ] 音频可视化反馈
- [ ] 支持多种主题
- [ ] 添加插件系统

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 💖 致谢

- [SpeechRecognition](https://github.com/Uberi/speech_recognition) - 强大的语音识别库
- [pynput](https://github.com/moses-palmer/pynput) - 跨平台的键盘和鼠标控制库
- [PyAudio](https://people.csail.mit.edu/hubert/pyaudio/) - Python 音频处理库

## 📧 联系

如有问题或建议，请提交 [Issue](https://github.com/YOUR_USERNAME/voice-input-tool/issues)。

---

**⭐ 如果这个项目对你有帮助，欢迎 Star！**
