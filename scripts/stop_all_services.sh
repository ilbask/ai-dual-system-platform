#!/bin/bash
# 停止所有服务（旅游推荐 + 股票分析）

echo "🛑 停止 AI 双系统平台"
echo "================================================"

# 获取脚本所在目录的父目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_DIR="$( cd "$SCRIPT_DIR/.." && pwd )"

cd "$PROJECT_DIR"

# 停止旅游推荐系统
echo "🌏 停止旅游推荐系统..."
if [ -f "scripts/deployment/stop_travel_web.sh" ]; then
    cd scripts/deployment
    ./stop_travel_web.sh
    cd "$PROJECT_DIR"
else
    # 尝试通过端口停止
    PORT=5001
    PID=$(lsof -ti:$PORT 2>/dev/null)
    if [ -n "$PID" ]; then
        kill $PID 2>/dev/null
        echo "✅ 已停止端口 $PORT 的服务"
    fi
fi

# 停止股票分析系统
echo ""
echo "📈 停止股票分析系统..."
if [ -f "scripts/stop_stock_analysis.sh" ]; then
    ./scripts/stop_stock_analysis.sh
else
    # 尝试通过端口停止
    PORT=5002
    PID=$(lsof -ti:$PORT 2>/dev/null)
    if [ -n "$PID" ]; then
        kill $PID 2>/dev/null
        echo "✅ 已停止端口 $PORT 的服务"
    fi
fi

# 等待服务停止
sleep 2

# 检查服务状态
echo ""
echo "================================================"
echo "📊 服务状态"
echo "================================================"

if lsof -Pi :5001 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "⚠️  旅游推荐系统：仍在运行"
else
    echo "✅ 旅游推荐系统：已停止"
fi

if lsof -Pi :5002 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "⚠️  股票分析系统：仍在运行"
else
    echo "✅ 股票分析系统：已停止"
fi

echo "================================================"
