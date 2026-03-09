#!/bin/bash
# 安装 Web 应用所需依赖

echo "====================================="
echo "📦 安装智能旅游系统 Web 依赖"
echo "====================================="
echo ""

python3 -m pip install --user flask

echo ""
echo "✅ 依赖安装完成！"
echo ""
echo "📝 下一步："
echo "1. 确保 .env 中配置了 DASHSCOPE_API_KEY"
echo "2. 运行: python3 app.py"
echo "3. 访问: http://localhost:5000"



