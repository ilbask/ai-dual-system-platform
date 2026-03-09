#!/bin/bash
# 安装所有必要的依赖包

echo "🚀 开始安装 LLM 对比智能体的依赖包..."
echo ""

# 检查 Python 版本
echo "📍 检测 Python 版本..."
python3 --version

# 使用 python3 -m pip 确保安装到正确的 Python 版本
echo "📦 安装核心库..."
python3 -m pip install --user langchain langchain-community langchain-openai

echo "📦 安装工具库..."
python3 -m pip install --user python-dotenv requests pandas matplotlib

echo "📦 安装各大模型 SDK..."
python3 -m pip install --user dashscope

echo ""
echo "✅ 所有依赖包安装完成！"
echo ""
echo "📝 下一步："
echo "1. 复制配置模板: cp env_template.txt .env"
echo "2. 编辑 .env 文件，填入你的 API 密钥"
echo "3. 运行程序: python3 large_model_comparison_agent.py"

