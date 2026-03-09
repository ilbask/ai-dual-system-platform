#!/bin/bash
# 
# LLM 对比智能体停止脚本
#

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="large_model_comparison_agent.py"
PID_FILE="$SCRIPT_DIR/.llm_agent.pid"

echo "====================================="
echo "LLM 对比智能体停止脚本"
echo "====================================="
echo ""

# 通过 PID 文件停止
if [ -f "$PID_FILE" ]; then
    PID=$(cat "$PID_FILE")
    echo "🔍 发现 PID 文件，进程 ID: $PID"
    
    if ps -p "$PID" > /dev/null 2>&1; then
        echo "🛑 正在停止进程..."
        kill "$PID" 2>/dev/null
        sleep 2
        
        # 检查进程是否还在运行
        if ps -p "$PID" > /dev/null 2>&1; then
            echo "🔨 进程未响应，强制停止..."
            kill -9 "$PID" 2>/dev/null
            sleep 1
        fi
        
        if ps -p "$PID" > /dev/null 2>&1; then
            echo "❌ 无法停止进程 $PID"
            exit 1
        else
            echo "✅ 进程已停止"
            rm -f "$PID_FILE"
        fi
    else
        echo "ℹ️  进程已不在运行"
        rm -f "$PID_FILE"
    fi
else
    echo "ℹ️  未找到 PID 文件"
fi

# 检查是否还有其他实例在运行
RUNNING_PIDS=$(pgrep -f "$PYTHON_SCRIPT")
if [ ! -z "$RUNNING_PIDS" ]; then
    echo ""
    echo "⚠️  发现其他运行实例: $RUNNING_PIDS"
    read -p "是否停止这些进程？(y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "🛑 停止所有实例..."
        pkill -9 -f "$PYTHON_SCRIPT"
        sleep 1
        echo "✅ 已停止所有实例"
    fi
else
    echo "✅ 没有运行中的进程"
fi

echo ""
echo "====================================="



