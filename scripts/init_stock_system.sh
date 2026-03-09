#!/bin/bash
# 初始化股票分析系统

echo "🔧 初始化股票分析系统"
echo "================================================"

# 获取脚本所在目录的父目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_DIR="$( cd "$SCRIPT_DIR/.." && pwd )"

cd "$PROJECT_DIR"

# 1. 创建必要的目录
echo "📁 创建目录结构..."
mkdir -p stock_analysis/{data_fetchers,analyzers}
mkdir -p logs
mkdir -p miniprogram/pages/stock

echo "✅ 目录创建完成"

# 2. 检查必要的文件
echo ""
echo "📄 检查必要文件..."

required_files=(
    "stock_analysis/__init__.py"
    "stock_analysis/data_fetchers/__init__.py"
    "stock_analysis/data_fetchers/stock_data.py"
    "stock_analysis/data_fetchers/news_fetcher.py"
    "stock_analysis/analyzers/__init__.py"
    "stock_analysis/analyzers/stock_analyzer.py"
    "app_stock.py"
    "templates/stock_analysis.html"
    "miniprogram/pages/stock/stock.wxml"
    "miniprogram/pages/stock/stock.wxss"
    "miniprogram/pages/stock/stock.js"
    "miniprogram/pages/stock/stock.json"
)

missing_files=()
for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        missing_files+=("$file")
        echo "❌ 缺失：$file"
    else
        echo "✅ 存在：$file"
    fi
done

if [ ${#missing_files[@]} -gt 0 ]; then
    echo ""
    echo "⚠️  警告：缺少 ${#missing_files[@]} 个文件"
    echo "请确保所有文件已创建"
else
    echo ""
    echo "✅ 所有必要文件已就绪"
fi

# 3. 检查依赖
echo ""
echo "📦 检查 Python 依赖..."

python3 -c "import flask" 2>/dev/null && echo "✅ flask" || echo "❌ flask (运行: pip3 install flask)"
python3 -c "import flask_cors" 2>/dev/null && echo "✅ flask-cors" || echo "❌ flask-cors (运行: pip3 install flask-cors)"
python3 -c "from langchain_community.llms import Tongyi" 2>/dev/null && echo "✅ langchain-community" || echo "❌ langchain-community (运行: pip3 install langchain-community)"
python3 -c "import requests" 2>/dev/null && echo "✅ requests" || echo "❌ requests (运行: pip3 install requests)"

# 4. 检查环境变量
echo ""
echo "🔑 检查环境变量..."

if [ -f ".env" ]; then
    if grep -q "DASHSCOPE_API_KEY" .env; then
        echo "✅ .env 文件存在且包含 DASHSCOPE_API_KEY"
    else
        echo "⚠️  .env 文件存在但未配置 DASHSCOPE_API_KEY"
    fi
else
    echo "❌ 未找到 .env 文件"
    echo "   请运行：cp env_template.txt .env"
fi

# 5. 测试组件
echo ""
echo "🧪 测试组件..."
echo "运行以下命令测试各组件："
echo ""
echo "  python3 stock_analysis/data_fetchers/stock_data.py"
echo "  python3 stock_analysis/data_fetchers/news_fetcher.py"
echo "  python3 stock_analysis/analyzers/stock_analyzer.py"

# 6. 总结
echo ""
echo "================================================"
echo "📊 初始化总结"
echo "================================================"

if [ ${#missing_files[@]} -eq 0 ]; then
    echo "✅ 文件检查：通过"
else
    echo "⚠️  文件检查：缺少 ${#missing_files[@]} 个文件"
fi

if [ -f ".env" ]; then
    echo "✅ 环境配置：已配置"
else
    echo "❌ 环境配置：未配置"
fi

echo ""
echo "下一步："
echo "1. 安装依赖：pip3 install -r requirements_stock.txt"
echo "2. 配置 .env：编辑 DASHSCOPE_API_KEY"
echo "3. 启动服务：./scripts/start_stock_analysis.sh"
echo "4. 访问应用：http://localhost:5002"
echo ""
echo "================================================"
