#!/bin/bash
# 
# LLM 对比智能体后台启动脚本
# 功能：在后台运行程序，适合长时间运行
#

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="large_model_comparison_agent.py"
PID_FILE="$SCRIPT_DIR/.llm_agent.pid"
LOG_FILE="$SCRIPT_DIR/llm_agent.log"

echo "====================================="
echo "LLM 对比智能体后台启动脚本"
echo "====================================="
echo ""

# 检查 Python 脚本是否存在
if [ ! -f "$SCRIPT_DIR/$PYTHON_SCRIPT" ]; then
    echo "❌ 错误: 找不到 $PYTHON_SCRIPT"
    exit 1
fi

# 检查是否有进程正在运行
echo "🔍 检查现有进程..."

if [ -f "$PID_FILE" ]; then
    OLD_PID=$(cat "$PID_FILE")
    if ps -p "$OLD_PID" > /dev/null 2>&1; then
        echo "⚠️  发现正在运行的进程 (PID: $OLD_PID)"
        echo "🛑 正在停止旧进程..."
        kill "$OLD_PID" 2>/dev/null
        sleep 2
        
        if ps -p "$OLD_PID" > /dev/null 2>&1; then
            echo "🔨 强制停止进程..."
            kill -9 "$OLD_PID" 2>/dev/null
            sleep 1
        fi
        
        echo "✅ 旧进程已停止"
        rm -f "$PID_FILE"
    else
        rm -f "$PID_FILE"
    fi
fi

# 检查通过进程名
RUNNING_PIDS=$(pgrep -f "$PYTHON_SCRIPT" | grep -v $$)
if [ ! -z "$RUNNING_PIDS" ]; then
    echo "🛑 停止其他运行实例..."
    pkill -9 -f "$PYTHON_SCRIPT"
    sleep 1
fi

echo ""
echo "🚀 在后台启动新进程..."
echo "📂 工作目录: $SCRIPT_DIR"
echo "📝 日志文件: $LOG_FILE"

# 切换到脚本目录
cd "$SCRIPT_DIR"

# 后台启动程序
nohup python3 "$PYTHON_SCRIPT" > "$LOG_FILE" 2>&1 &
NEW_PID=$!

# 等待一下确保进程启动
sleep 2

# 验证进程是否成功启动
if ps -p "$NEW_PID" > /dev/null 2>&1; then
    echo "$NEW_PID" > "$PID_FILE"
    echo ""
    echo "✅ 程序已在后台启动"
    echo "📋 进程 ID: $NEW_PID"
    echo "📝 查看日志: tail -f $LOG_FILE"
    echo "🛑 停止程序: ./stop.sh"
    echo ""
else
    echo ""
    echo "❌ 进程启动失败，请检查日志文件："
    echo "   tail -n 50 $LOG_FILE"
    echo ""
    exit 1
fi



