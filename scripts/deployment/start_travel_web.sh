#!/bin/bash
# 
# 智能旅游建议系统 Web 服务启动脚本
# 功能：检查进程是否存在，存在则先杀死，然后重新启动
#

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="app.py"
PID_FILE="$SCRIPT_DIR/.travel_web.pid"
LOG_FILE="$SCRIPT_DIR/travel_web.log"

echo "====================================="
echo "🌏 智能旅游系统 Web 服务启动脚本"
echo "====================================="
echo ""

# 检查 Python 脚本是否存在
if [ ! -f "$SCRIPT_DIR/$PYTHON_SCRIPT" ]; then
    echo "❌ 错误: 找不到 $PYTHON_SCRIPT"
    exit 1
fi

# 检查依赖
echo "🔍 检查依赖..."
python3 -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Flask 未安装，正在安装..."
    python3 -m pip install --user flask
fi

python3 -c "from langchain_community.llms import Tongyi" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  LangChain 未安装，请运行: ./install_dependencies.sh"
fi

# 检查 .env 配置
if [ ! -f "$SCRIPT_DIR/.env" ]; then
    echo "⚠️  警告: 未找到 .env 配置文件"
    echo "ℹ️  提示: 复制 env_template.txt 为 .env 并配置 DASHSCOPE_API_KEY"
fi

echo ""

# 检查是否有进程正在运行
echo "🔍 检查现有进程..."

# 方法1: 通过 PID 文件检查
if [ -f "$PID_FILE" ]; then
    OLD_PID=$(cat "$PID_FILE")
    if ps -p "$OLD_PID" > /dev/null 2>&1; then
        echo "⚠️  发现正在运行的进程 (PID: $OLD_PID)"
        echo "🛑 正在停止旧进程..."
        kill "$OLD_PID" 2>/dev/null
        sleep 2
        
        # 如果进程还存在，强制杀死
        if ps -p "$OLD_PID" > /dev/null 2>&1; then
            echo "🔨 强制停止进程..."
            kill -9 "$OLD_PID" 2>/dev/null
            sleep 1
        fi
        
        if ps -p "$OLD_PID" > /dev/null 2>&1; then
            echo "❌ 无法停止进程 $OLD_PID"
            exit 1
        else
            echo "✅ 旧进程已停止"
            rm -f "$PID_FILE"
        fi
    else
        echo "ℹ️  PID 文件存在但进程已不在运行，清理 PID 文件"
        rm -f "$PID_FILE"
    fi
fi

# 方法2: 通过进程名检查（备用）
RUNNING_PIDS=$(pgrep -f "$PYTHON_SCRIPT" | grep -v $$)
if [ ! -z "$RUNNING_PIDS" ]; then
    echo "⚠️  发现其他运行中的实例: $RUNNING_PIDS"
    echo "🛑 正在停止所有相关进程..."
    pkill -f "$PYTHON_SCRIPT"
    sleep 2
    
    # 检查是否还有残留进程
    RUNNING_PIDS=$(pgrep -f "$PYTHON_SCRIPT")
    if [ ! -z "$RUNNING_PIDS" ]; then
        echo "🔨 强制停止残留进程..."
        pkill -9 -f "$PYTHON_SCRIPT"
        sleep 1
    fi
    echo "✅ 所有旧进程已停止"
fi

echo ""
echo "🚀 启动 Web 服务..."
echo "📂 工作目录: $SCRIPT_DIR"
echo "📄 Python 脚本: $PYTHON_SCRIPT"
echo "📝 日志文件: $LOG_FILE"
echo ""

# 切换到脚本目录
cd "$SCRIPT_DIR"

# 启动程序（前台运行）
echo "▶️  执行命令: python3 $PYTHON_SCRIPT"
echo "====================================="
echo "📍 Web 服务将在以下地址启动："
echo "   http://localhost:5001"
echo ""
echo "🛑 按 Ctrl+C 停止服务"
echo "====================================="
echo ""

python3 "$PYTHON_SCRIPT" 2>&1 | tee "$LOG_FILE"

# 捕获退出码
EXIT_CODE=$?

echo ""
echo "====================================="
if [ $EXIT_CODE -eq 0 ]; then
    echo "✅ 服务正常退出"
else
    echo "❌ 服务异常退出 (退出码: $EXIT_CODE)"
fi
echo "====================================="

exit $EXIT_CODE

