#!/bin/bash
# 停止微信小程序后端 API 服务

echo "🛑 停止智能旅游推荐系统 - 微信小程序后端 API"
echo "================================================"

# 获取脚本所在目录的父目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_DIR="$( cd "$SCRIPT_DIR/.." && pwd )"

cd "$PROJECT_DIR"

# 检查 PID 文件
if [ -f "logs/miniprogram.pid" ]; then
    PID=$(cat logs/miniprogram.pid)
    
    if ps -p $PID > /dev/null 2>&1; then
        echo "📍 找到进程 PID: $PID"
        echo "🛑 正在停止..."
        kill $PID
        sleep 2
        
        # 检查是否成功停止
        if ps -p $PID > /dev/null 2>&1; then
            echo "⚠️  进程未响应，强制停止..."
            kill -9 $PID
        fi
        
        echo "✅ 服务已停止"
        rm logs/miniprogram.pid
    else
        echo "⚠️  进程 $PID 不存在"
        rm logs/miniprogram.pid
    fi
else
    echo "⚠️  未找到 PID 文件，尝试通过端口查找..."
    
    # 通过端口查找进程
    PORT=5001
    PID=$(lsof -ti:$PORT 2>/dev/null)
    
    if [ -n "$PID" ]; then
        echo "📍 找到占用端口 $PORT 的进程 PID: $PID"
        echo "🛑 正在停止..."
        kill $PID
        sleep 2
        
        # 检查是否成功停止
        if lsof -Pi :$PORT -sTCP:LISTEN -t >/dev/null 2>&1; then
            echo "⚠️  进程未响应，强制停止..."
            kill -9 $PID
        fi
        
        echo "✅ 服务已停止"
    else
        echo "ℹ️  未找到运行中的服务"
    fi
fi

echo "================================================"
