#!/bin/bash
# 启动所有服务（旅游推荐 + 股票分析）

echo "🚀 启动 AI 双系统平台"
echo "================================================"
echo "🌏 旅游推荐系统 - 端口 5001"
echo "📈 股票分析系统 - 端口 5002"
echo "================================================"

# 获取脚本所在目录的父目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_DIR="$( cd "$SCRIPT_DIR/.." && pwd )"

cd "$PROJECT_DIR"

# 检查环境
if [ ! -f ".env" ]; then
    echo "❌ 错误：未找到 .env 文件"
    exit 1
fi

# 创建日志目录
mkdir -p logs

# 启动旅游推荐系统
echo ""
echo "🌏 启动旅游推荐系统..."
if [ -f "scripts/deployment/start_travel_web_bg.sh" ]; then
    cd scripts/deployment
    ./start_travel_web_bg.sh
    cd "$PROJECT_DIR"
    echo "✅ 旅游推荐系统已启动（端口 5001）"
else
    echo "⚠️  未找到旅游系统启动脚本"
fi

# 等待 2 秒
sleep 2

# 启动股票分析系统
echo ""
echo "📈 启动股票分析系统..."

# 检查端口
PORT=5002
if lsof -Pi :$PORT -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "⚠️  端口 $PORT 已被占用，跳过启动"
else
    nohup python3 app_stock.py > logs/stock_analysis.log 2>&1 &
    PID=$!
    echo $PID > logs/stock_analysis.pid
    echo "✅ 股票分析系统已启动（端口 5002）"
    echo "📍 PID: $PID"
fi

# 等待服务启动
sleep 3

# 检查服务状态
echo ""
echo "================================================"
echo "📊 服务状态"
echo "================================================"

if lsof -Pi :5001 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "✅ 旅游推荐系统：运行中（端口 5001）"
    echo "   访问地址：http://localhost:5001"
else
    echo "❌ 旅游推荐系统：未运行"
fi

if lsof -Pi :5002 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "✅ 股票分析系统：运行中（端口 5002）"
    echo "   访问地址：http://localhost:5002"
else
    echo "❌ 股票分析系统：未运行"
fi

echo ""
echo "================================================"
echo "📝 日志文件"
echo "================================================"
echo "旅游系统：logs/travel_web.log"
echo "股票系统：logs/stock_analysis.log"
echo ""
echo "查看日志："
echo "  tail -f logs/travel_web.log"
echo "  tail -f logs/stock_analysis.log"
echo ""
echo "停止所有服务："
echo "  ./scripts/stop_all_services.sh"
echo "================================================"
