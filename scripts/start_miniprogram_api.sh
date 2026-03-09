#!/bin/bash
# 启动微信小程序后端 API 服务

echo "🚀 启动智能旅游推荐系统 - 微信小程序后端 API"
echo "================================================"

# 获取脚本所在目录的父目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_DIR="$( cd "$SCRIPT_DIR/.." && pwd )"

cd "$PROJECT_DIR"

# 检查 Python 环境
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误：未找到 python3"
    exit 1
fi

# 检查必要的文件
if [ ! -f "app_miniprogram.py" ]; then
    echo "❌ 错误：未找到 app_miniprogram.py"
    exit 1
fi

if [ ! -f ".env" ]; then
    echo "⚠️  警告：未找到 .env 文件，请先配置环境变量"
    exit 1
fi

# 检查依赖
echo "📦 检查依赖..."
python3 -c "import flask" 2>/dev/null || {
    echo "❌ 缺少依赖：flask"
    echo "请运行：pip3 install flask flask-cors"
    exit 1
}

python3 -c "import flask_cors" 2>/dev/null || {
    echo "❌ 缺少依赖：flask-cors"
    echo "请运行：pip3 install flask-cors"
    exit 1
}

# 检查端口是否被占用
PORT=5001
if lsof -Pi :$PORT -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "⚠️  端口 $PORT 已被占用"
    echo "是否停止现有服务？(y/n)"
    read -r response
    if [[ "$response" =~ ^[Yy]$ ]]; then
        echo "🛑 停止现有服务..."
        lsof -ti:$PORT | xargs kill -9 2>/dev/null
        sleep 2
    else
        echo "❌ 取消启动"
        exit 1
    fi
fi

# 创建日志目录
mkdir -p logs

# 启动方式选择
echo ""
echo "请选择启动方式："
echo "1) 前台运行（开发环境，可查看实时日志）"
echo "2) 后台运行（生产环境，使用 gunicorn）"
echo "3) 后台运行（开发环境，使用 python）"
read -p "请输入选项 (1/2/3): " choice

case $choice in
    1)
        echo "✅ 前台运行模式"
        echo "================================================"
        python3 app_miniprogram.py
        ;;
    2)
        # 检查 gunicorn
        if ! command -v gunicorn &> /dev/null; then
            echo "❌ 未找到 gunicorn"
            echo "请运行：pip3 install gunicorn"
            exit 1
        fi
        
        echo "✅ 后台运行模式（gunicorn）"
        echo "================================================"
        
        # 启动 gunicorn
        nohup gunicorn -w 4 -b 0.0.0.0:5001 \
            --timeout 120 \
            --access-logfile logs/miniprogram_access.log \
            --error-logfile logs/miniprogram_error.log \
            app_miniprogram:app > logs/miniprogram.log 2>&1 &
        
        PID=$!
        echo "✅ 服务已启动"
        echo "📍 PID: $PID"
        echo "📍 API 地址: http://localhost:5001/api"
        echo "📝 日志文件: logs/miniprogram.log"
        echo ""
        echo "查看日志："
        echo "  tail -f logs/miniprogram.log"
        echo ""
        echo "停止服务："
        echo "  kill $PID"
        echo "  或运行: ./scripts/stop_miniprogram_api.sh"
        
        # 保存 PID
        echo $PID > logs/miniprogram.pid
        ;;
    3)
        echo "✅ 后台运行模式（python）"
        echo "================================================"
        
        # 启动 Python
        nohup python3 app_miniprogram.py > logs/miniprogram.log 2>&1 &
        
        PID=$!
        echo "✅ 服务已启动"
        echo "📍 PID: $PID"
        echo "📍 API 地址: http://localhost:5001/api"
        echo "📝 日志文件: logs/miniprogram.log"
        echo ""
        echo "查看日志："
        echo "  tail -f logs/miniprogram.log"
        echo ""
        echo "停止服务："
        echo "  kill $PID"
        echo "  或运行: ./scripts/stop_miniprogram_api.sh"
        
        # 保存 PID
        echo $PID > logs/miniprogram.pid
        ;;
    *)
        echo "❌ 无效的选项"
        exit 1
        ;;
esac
