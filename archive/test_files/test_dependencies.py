#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
依赖检查脚本 - 验证所有必需的库是否正确安装
"""
import sys

def check_dependency(module_name, import_statement=None):
    """检查单个依赖是否已安装"""
    try:
        if import_statement:
            exec(import_statement)
        else:
            __import__(module_name)
        print(f"✅ {module_name:30s} 已安装")
        return True
    except ImportError as e:
        print(f"❌ {module_name:30s} 未安装 - {str(e)}")
        return False
    except Exception as e:
        print(f"⚠️  {module_name:30s} 导入异常 - {str(e)}")
        return False

def main():
    print("=" * 60)
    print("🔍 开始检查依赖包...")
    print("=" * 60)
    print(f"📍 Python 版本: {sys.version}")
    print("=" * 60)
    
    dependencies = [
        ("基础库", [
            ("os", None),
            ("json", None),
            ("time", None),
            ("hmac", None),
            ("hashlib", None),
        ]),
        ("数据处理和可视化", [
            ("pandas", None),
            ("matplotlib", None),
            ("requests", None),
        ]),
        ("环境变量", [
            ("dotenv", "from dotenv import load_dotenv"),
        ]),
        ("LangChain 核心", [
            ("langchain", None),
            ("langchain_core", None),
            ("langchain_community", None),
            ("langchain_openai", None),
        ]),
        ("LangChain 组件", [
            ("langchain_community.llms", "from langchain_community.llms import Tongyi, QianfanLLMEndpoint"),
            ("langchain_openai", "from langchain_openai import ChatOpenAI"),
            ("langchain_core.messages", "from langchain_core.messages import HumanMessage"),
        ]),
        ("大模型 SDK", [
            ("dashscope", None),
            ("qianfan", None),
        ]),
    ]
    
    all_passed = True
    
    for category, libs in dependencies:
        print(f"\n📦 {category}:")
        print("-" * 60)
        for lib_name, import_stmt in libs:
            if not check_dependency(lib_name, import_stmt):
                all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ 所有依赖检查通过！可以运行程序了！")
        print("\n下一步：")
        print("1. 配置 API 密钥: cp env_template.txt .env && nano .env")
        print("2. 运行程序: python3 large_model_comparison_agent.py")
    else:
        print("❌ 有依赖未安装，请运行以下命令安装：")
        print("\npython3 -m pip install --user langchain langchain-community langchain-openai \\")
        print("  python-dotenv requests pandas matplotlib dashscope qianfan")
    print("=" * 60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())



