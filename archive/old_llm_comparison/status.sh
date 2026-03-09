#!/bin/bash
# 
# LLM 对比智能体状态检查脚本
#

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="large_model_comparison_agent.py"
PID_FILE="$SCRIPT_DIR/.llm_agent.pid"
LOG_FILE="$SCRIPT_DIR/llm_agent.log"

echo "====================================="
echo "LLM 对比智能体状态"
echo "====================================="
echo ""

# 检查 PID 文件
if [ -f "$PID_FILE" ]; then
    PID=$(cat "$PID_FILE")
    echo "📋 PID 文件: $PID_FILE"
    echo "🆔 进程 ID: $PID"
    
    if ps -p "$PID" > /dev/null 2>&1; then
        echo "✅ 状态: 运行中"
        
        # 显示进程信息
        echo ""
        echo "📊 进程信息:"
        ps -p "$PID" -o pid,ppid,user,%cpu,%mem,etime,command | tail -n 1
        
        # 显示最近的日志
        if [ -f "$LOG_FILE" ]; then
            echo ""
            echo "📝 最近日志 (最后 10 行):"
            echo "-----------------------------------"
            tail -n 10 "$LOG_FILE"
        fi
    else
        echo "❌ 状态: 已停止 (PID 文件存在但进程不在运行)"
        rm -f "$PID_FILE"
    fi
else
    echo "ℹ️  未找到 PID 文件"
fi

# 检查是否有其他实例
echo ""
echo "🔍 检查所有相关进程:"
RUNNING_PIDS=$(pgrep -f "$PYTHON_SCRIPT")
if [ ! -z "$RUNNING_PIDS" ]; then
    echo "找到以下进程:"
    ps -p $RUNNING_PIDS -o pid,ppid,user,%cpu,%mem,etime,command
else
    echo "❌ 没有运行中的进程"
fi

echo ""
echo "====================================="
echo "📂 工作目录: $SCRIPT_DIR"
if [ -f "$LOG_FILE" ]; then
    echo "📝 日志文件: $LOG_FILE ($(du -h "$LOG_FILE" | cut -f1))"
fi
echo "====================================="



