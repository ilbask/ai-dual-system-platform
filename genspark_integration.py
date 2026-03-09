#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genspark AI 集成模块（基于 Genspark2API）
通过 LangChain 的 ChatOpenAI 接口与 Genspark 交互
"""

import os
from typing import Optional, List
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()


class GensparkLLM:
    """
    Genspark LLM 包装器
    
    使用说明：
    1. 部署 Genspark2API 服务（Docker）
    2. 配置环境变量：
       - GENSPARK_API_KEY: API_SECRET（自定义密钥）
       - GENSPARK_BASE_URL: Genspark2API 地址（默认 http://localhost:7055/v1）
    3. 使用本类调用 Genspark AI
    
    示例：
        llm = GensparkLLM(model="gpt-4.1")
        response = llm.invoke("你好")
    """
    
    def __init__(
        self,
        model: str = "gpt-4.1",
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 2000,
        streaming: bool = False,
        **kwargs
    ):
        """
        初始化 Genspark LLM
        
        Args:
            model: 模型名称（支持的模型见文档）
                - OpenAI: gpt-4.1, gpt-5, o1, o3 等
                - Claude: claude-opus-4, claude-sonnet-4 等
                - Gemini: gemini-2.5-pro, gemini-2.5-flash 等
                - DeepSeek: deep-seek-v3, deep-seek-r1
                - 添加 -search 后缀启用联网搜索
            api_key: API 密钥（对应 Genspark2API 的 API_SECRET）
            base_url: Genspark2API 基础 URL
            temperature: 温度参数（0-1）
            max_tokens: 最大 token 数
            streaming: 是否启用流式输出
            **kwargs: 其他参数
        """
        self.model_name = model
        
        # 获取配置
        self.api_key = api_key or os.getenv('GENSPARK_API_KEY')
        self.base_url = base_url or os.getenv(
            'GENSPARK_BASE_URL',
            'http://localhost:7055/v1'
        )
        
        if not self.api_key:
            raise ValueError(
                "未找到 Genspark API Key。\n"
                "请设置环境变量 GENSPARK_API_KEY，\n"
                "或在初始化时传入 api_key 参数。"
            )
        
        # 初始化 ChatOpenAI（Genspark2API 兼容 OpenAI 接口）
        self.llm = ChatOpenAI(
            model=self.model_name,
            api_key=self.api_key,
            base_url=self.base_url,
            temperature=temperature,
            max_tokens=max_tokens,
            streaming=streaming,
            **kwargs
        )
    
    def invoke(self, prompt: str, system_message: Optional[str] = None) -> str:
        """
        调用 Genspark（兼容 LangChain 接口）
        
        Args:
            prompt: 用户提示词
            system_message: 系统消息（可选）
            
        Returns:
            AI 响应文本
        """
        messages = []
        
        # 添加系统消息
        if system_message:
            messages.append(SystemMessage(content=system_message))
        
        # 添加用户消息
        messages.append(HumanMessage(content=prompt))
        
        try:
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
            raise RuntimeError(f"Genspark API 调用失败：{str(e)}")
    
    def stream(self, prompt: str, system_message: Optional[str] = None):
        """
        流式调用 Genspark
        
        Args:
            prompt: 用户提示词
            system_message: 系统消息（可选）
            
        Yields:
            逐个返回的文本块
        """
        messages = []
        
        if system_message:
            messages.append(SystemMessage(content=system_message))
        
        messages.append(HumanMessage(content=prompt))
        
        try:
            for chunk in self.llm.stream(messages):
                yield chunk.content
        except Exception as e:
            raise RuntimeError(f"Genspark 流式调用失败：{str(e)}")
    
    def __call__(self, prompt: str) -> str:
        """支持直接调用"""
        return self.invoke(prompt)
    
    @property
    def _llm_type(self) -> str:
        """返回 LLM 类型"""
        return f"genspark-{self.model_name}"


# 支持的模型列表
SUPPORTED_MODELS = {
    # OpenAI
    "gpt-4.1": "GPT-4.1",
    "gpt-5": "GPT-5",
    "gpt-5-pro": "GPT-5 Pro",
    "o1": "O1",
    "o3": "O3",
    "o3-pro": "O3 Pro",
    
    # Claude
    "claude-opus-4": "Claude Opus 4",
    "claude-sonnet-4": "Claude Sonnet 4",
    "claude-sonnet-4-5": "Claude Sonnet 4.5",
    "claude-3-7-sonnet": "Claude 3.7 Sonnet",
    
    # Gemini
    "gemini-2.5-pro": "Gemini 2.5 Pro",
    "gemini-2.5-flash": "Gemini 2.5 Flash",
    "gemini-2.0-flash": "Gemini 2.0 Flash",
    
    # DeepSeek
    "deep-seek-v3": "DeepSeek V3",
    "deep-seek-r1": "DeepSeek R1",
    
    # Grok
    "grok-4-0709": "Grok 4",
}


# 使用示例
if __name__ == '__main__':
    """
    测试 Genspark 集成
    """
    
    print("=" * 70)
    print("🌟 Genspark AI 集成测试（基于 Genspark2API）")
    print("=" * 70)
    print()
    
    # 检查配置
    api_key = os.getenv('GENSPARK_API_KEY')
    base_url = os.getenv('GENSPARK_BASE_URL', 'http://localhost:7055/v1')
    
    if not api_key:
        print("❌ 未配置 GENSPARK_API_KEY")
        print()
        print("📝 配置步骤：")
        print()
        print("1️⃣  获取 Genspark Cookie：")
        print("   - 访问 https://www.genspark.ai 并登录")
        print("   - 按 F12 打开开发者工具 → Network 标签")
        print("   - 发送问题，找到请求中的 Cookie: session_id=xxxxx")
        print()
        print("2️⃣  部署 Genspark2API（Docker）：")
        print("   docker run -d --name genspark2api \\")
        print("     -p 7055:7055 \\")
        print("     -e GS_COOKIE=\"session_id=你的cookie\" \\")
        print("     -e API_SECRET=\"your_secret_key\" \\")
        print("     deanxv/genspark2api:latest")
        print()
        print("3️⃣  在 .env 文件中添加：")
        print("   GENSPARK_API_KEY=your_secret_key")
        print("   GENSPARK_BASE_URL=http://localhost:7055/v1")
        print()
        exit(1)
    
    print("✅ 配置检查通过")
    print(f"   API Key: {api_key[:20]}...")
    print(f"   Base URL: {base_url}")
    print()
    
    # 测试 1: 基本对话
    print("📡 测试 1: 基本对话（GPT-4.1）")
    print("-" * 70)
    try:
        llm = GensparkLLM(model="gpt-4.1")
        response = llm.invoke("你好，请用一句话介绍自己")
        print(f"✅ 响应: {response}")
        print()
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")
        print()
    
    # 测试 2: Claude 模型
    print("📡 测试 2: Claude Sonnet 4")
    print("-" * 70)
    try:
        llm = GensparkLLM(model="claude-sonnet-4", temperature=0.8)
        response = llm.invoke(
            "推荐北京三日游",
            system_message="你是专业的旅游顾问"
        )
        print(f"✅ 响应: {response[:200]}...")
        print()
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")
        print()
    
    # 测试 3: 联网搜索
    print("📡 测试 3: 联网搜索模式（Gemini + Search）")
    print("-" * 70)
    try:
        llm = GensparkLLM(model="gemini-2.5-pro-search")
        response = llm.invoke("2026年最新的AI技术趋势是什么？")
        print(f"✅ 响应: {response[:200]}...")
        print()
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")
        print()
    
    # 测试 4: 流式输出
    print("📡 测试 4: 流式输出")
    print("-" * 70)
    try:
        llm = GensparkLLM(model="gpt-4.1", streaming=True)
        print("✅ 流式响应: ", end="", flush=True)
        for chunk in llm.stream("用一句话介绍人工智能"):
            print(chunk, end="", flush=True)
        print("\n")
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")
        print()
    
    print("=" * 70)
    print("✅ 测试完成")
    print("=" * 70)
    print()
    print("💡 支持的模型：")
    for model_id, model_name in list(SUPPORTED_MODELS.items())[:5]:
        print(f"   - {model_id}: {model_name}")
    print(f"   ... 还有 {len(SUPPORTED_MODELS) - 5} 个模型")
    print()
    print("🔍 添加 -search 后缀启用联网搜索：gpt-4.1-search")
