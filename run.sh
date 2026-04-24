#!/bin/bash
# 语音输入工具启动脚本

cd "$(dirname "$0")"

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "错误：虚拟环境不存在，请先运行安装脚本"
    exit 1
fi

# 激活虚拟环境并启动程序
source venv/bin/activate
echo "正在启动语音输入工具..."
python -u main.py
