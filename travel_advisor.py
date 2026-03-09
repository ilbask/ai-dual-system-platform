#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能旅游建议系统
整合阿里千问 AI / Genspark AI 和多个旅游网站数据，提供个性化旅行建议
支持提示词优化和 HTML 网页生成
"""
import os
import json
import time
from typing import Dict, List, Optional
from dotenv import load_dotenv
from langchain_community.llms import Tongyi
import re

# 加载环境变量
load_dotenv()

# 尝试导入 Genspark（可选）
try:
    from genspark_integration import GensparkLLM
    GENSPARK_AVAILABLE = True
except ImportError:
    GENSPARK_AVAILABLE = False
    print("⚠️  Genspark 集成模块未找到，仅使用阿里千问")

# 尝试导入提示词优化器（可选）
try:
    from prompt_optimizer import PromptOptimizer
    PROMPT_OPTIMIZER_AVAILABLE = True
except ImportError:
    PROMPT_OPTIMIZER_AVAILABLE = False
    print("⚠️  提示词优化器未找到，使用默认提示词")

# 尝试导入缓存管理器（可选）
try:
    from cache_manager import TwoLayerCacheManager
    CACHE_AVAILABLE = True
except ImportError:
    CACHE_AVAILABLE = False
    print("⚠️  缓存管理器未找到，缓存功能不可用")


class TravelDataFetcher:
    """旅游数据获取器 - 模拟从各大旅游网站获取数据"""
    
    def __init__(self):
        # 这里使用模拟数据，实际使用时可替换为真实 API 调用
        self.travel_databases = {
            "xiaohongshu": self._get_xiaohongshu_data(),
            "mafengwo": self._get_mafengwo_data(),
            "ctrip": self._get_ctrip_data(),
            "qunar": self._get_qunar_data(),
            "lvmama": self._get_lvmama_data()
        }
    
    def _get_xiaohongshu_data(self):
        """模拟小红书旅游数据"""
        return {
            "热门目的地": ["成都", "大理", "杭州", "厦门", "重庆", "西安", "北京", "上海"],
            "特色": "网红打卡地、美食探店、文艺清新、摄影圣地",
            "用户画像": "年轻人、文艺青年、美食爱好者"
        }
    
    def _get_mafengwo_data(self):
        """模拟马蜂窝旅游数据"""
        return {
            "热门目的地": ["三亚", "丽江", "桂林", "黄山", "九寨沟", "张家界", "稻城亚丁"],
            "特色": "自由行攻略、深度游、小众景点、当地体验",
            "用户画像": "自由行爱好者、深度旅行者"
        }
    
    def _get_ctrip_data(self):
        """模拟携程旅游数据"""
        return {
            "热门目的地": ["海南", "云南", "西藏", "新疆", "四川", "广西", "贵州"],
            "特色": "跟团游、自由行套餐、酒店+机票、性价比高",
            "用户画像": "家庭出游、商务旅行、全龄段"
        }
    
    def _get_qunar_data(self):
        """模拟去哪儿旅游数据"""
        return {
            "热门目的地": ["青岛", "苏州", "南京", "武汉", "长沙", "郑州", "济南"],
            "特色": "特价机票、周边游、短途游、性价比",
            "用户画像": "预算有限、周末游、短途游"
        }
    
    def _get_lvmama_data(self):
        """模拟驴妈妈旅游数据"""
        return {
            "热门目的地": ["普陀山", "峨眉山", "泰山", "华山", "衡山", "恒山"],
            "特色": "景区门票、周边游、亲子游、主题乐园",
            "用户画像": "亲子家庭、景区游玩"
        }
    
    def search_destinations(self, query: str) -> Dict:
        """根据查询搜索相关目的地信息"""
        results = {}
        query_lower = query.lower()
        
        for platform, data in self.travel_databases.items():
            # 简单的关键词匹配
            matched_destinations = [
                dest for dest in data["热门目的地"]
                if dest in query or any(keyword in query for keyword in ["海边", "山", "古城", "美食"])
            ]
            
            if matched_destinations or len(matched_destinations) == 0:
                results[platform] = {
                    "平台": platform,
                    "推荐目的地": data["热门目的地"][:5],  # 返回前5个
                    "特色": data["特色"],
                    "用户画像": data["用户画像"]
                }
        
        return results


class TravelAdvisor:
    """智能旅游顾问"""
    
    def __init__(
        self,
        use_genspark: bool = False,
        genspark_model: str = "gpt-4.1",
        use_prompt_optimizer: bool = True,
        enable_cache: bool = True,
        cache_similarity_threshold: float = 0.8
    ):
        """
        初始化智能旅游顾问
        
        Args:
            use_genspark: 是否使用 Genspark AI（默认 False，使用阿里千问）
            genspark_model: Genspark 模型名称（默认 gpt-4.1）
                支持的模型：
                - OpenAI: gpt-4.1, gpt-5, o1, o3
                - Claude: claude-opus-4, claude-sonnet-4
                - Gemini: gemini-2.5-pro, gemini-2.5-flash
                - DeepSeek: deep-seek-v3, deep-seek-r1
                - 添加 -search 后缀启用联网搜索
            use_prompt_optimizer: 是否使用提示词优化器（默认 False）
            enable_cache: 是否启用缓存（默认 True）
            cache_similarity_threshold: 缓存相似度阈值（默认 0.8 = 80%）
        """
        print("🚀 初始化智能旅游顾问...")
        self.use_genspark = use_genspark
        self.genspark_model = genspark_model
        self.use_prompt_optimizer = use_prompt_optimizer
        self.enable_cache = enable_cache
        
        self.llm = self._init_llm()
        # 保持向后兼容
        self.qwen = self.llm
        self.data_fetcher = TravelDataFetcher()
        
        # 初始化提示词优化器
        if self.use_prompt_optimizer and PROMPT_OPTIMIZER_AVAILABLE:
            self.prompt_optimizer = PromptOptimizer()
            print("✅ 提示词优化器已启用")
        else:
            self.prompt_optimizer = None
        
        # 初始化两层缓存
        if self.enable_cache and CACHE_AVAILABLE:
            self.cache_manager = TwoLayerCacheManager(
                cache_dir="./cache",
                similarity_threshold=cache_similarity_threshold
            )
            print("✅ 两层缓存系统已启用")
        else:
            self.cache_manager = None
            if not CACHE_AVAILABLE:
                print("⚠️  缓存管理器未找到，缓存功能不可用")
        
        print("✅ 初始化完成！\n")
    
    def _init_llm(self):
        """初始化 AI 模型（支持阿里千问或 Genspark）"""
        # 优先使用 Genspark（如果用户指定）
        if self.use_genspark and GENSPARK_AVAILABLE:
            try:
                api_key = os.getenv("GENSPARK_API_KEY")
                if api_key:
                    print(f"🌟 使用 Genspark AI（模型: {self.genspark_model}）")
                    return GensparkLLM(
                        model=self.genspark_model,
                        temperature=0.7,
                        max_tokens=2000
                    )
                else:
                    print("⚠️  未配置 GENSPARK_API_KEY，回退到阿里千问")
            except Exception as e:
                print(f"⚠️  Genspark 初始化失败：{e}")
                print("    回退到阿里千问...")
        
        # 使用阿里千问（默认）
        try:
            api_key = os.getenv("DASHSCOPE_API_KEY")
            if not api_key:
                print("⚠️  警告：未配置阿里千问 API Key，将无法使用 AI 建议功能")
                return None
            print("🤖 使用阿里千问 AI（模型: qwen-turbo）")
            return Tongyi(
                model_name="qwen-turbo",
                dashscope_api_key=api_key,
                temperature=0.7
            )
        except Exception as e:
            print(f"⚠️  阿里千问初始化失败：{e}")
            return None
    
    def get_travel_advice(self, user_query: str) -> Dict:
        """获取综合旅游建议"""
        print(f"\n{'='*60}")
        print(f"📝 用户需求：{user_query}")
        print(f"{'='*60}\n")
        
        # 1. 从旅游网站获取数据
        print("🔍 正在搜索各大旅游网站...")
        travel_data = self.data_fetcher.search_destinations(user_query)
        
        print(f"✅ 已搜索 {len(travel_data)} 个旅游平台\n")
        
        # 2. 使用千问生成AI建议
        ai_advice = None
        if self.qwen:
            print("🤖 正在请求阿里千问生成智能建议...")
            ai_advice = self._get_ai_recommendation(user_query, travel_data)
            print("✅ AI 建议生成完成\n")
        else:
            print("⚠️  跳过 AI 建议（未配置 API Key）\n")
        
        # 3. 整合结果
        result = {
            "用户需求": user_query,
            "旅游网站数据": travel_data,
            "AI智能建议": ai_advice,
            "生成时间": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        return result
    
    def _get_ai_recommendation(self, query: str, travel_data: Dict) -> str:
        """使用 AI 生成智能推荐（支持缓存）"""
        # 构建 prompt
        platform_summary = "\n".join([
            f"- {platform.upper()}: 推荐{', '.join(data['推荐目的地'][:3])}等地，特色是{data['特色']}"
            for platform, data in travel_data.items()
        ])
        
        prompt = f"""作为专业的旅游顾问，请根据以下信息为用户提供最佳旅行建议：

用户需求：{query}

各大旅游平台推荐：
{platform_summary}

请按照以下结构给出建议（使用清晰的格式）：

1. 最推荐的目的地
为用户推荐3个最适合的目的地，每个目的地说明：
- 推荐理由
- 核心亮点
- 适合人群

2. 预算和时长建议
- 建议旅行天数
- 预算范围（交通、住宿、餐饮、门票）
- 性价比分析

3. 行程规划建议
- Day 1-3 的简要行程安排
- 必去景点推荐
- 美食推荐

4. 实用贴士
- 最佳旅行时间
- 交通方式
- 注意事项

请用友好、专业的语气回答，内容实用且有针对性。使用数字序号、短句和要点形式，便于阅读。"""

        # 尝试从第二层缓存获取
        if self.cache_manager:
            cache_result = self.cache_manager.get_ai_result(prompt)
            if cache_result:
                result, similarity = cache_result
                print(f"⚡ 第二层缓存命中！（相似度：{similarity:.2%}）")
                return result
        
        # 缓存未命中，调用 AI
        try:
            response = self.qwen.invoke(prompt)
            result = response if isinstance(response, str) else str(response)
            
            # 保存到第二层缓存
            if self.cache_manager:
                self.cache_manager.set_ai_result(prompt, result)
            
            return result
        except Exception as e:
            return f"AI 建议生成失败：{str(e)}"
    
    def print_advice(self, advice: Dict):
        """美化打印建议结果"""
        print("\n" + "="*60)
        print("🎯 综合旅游建议报告")
        print("="*60 + "\n")
        
        # 打印旅游网站数据
        print("📊 各大旅游平台推荐：\n")
        for platform, data in advice["旅游网站数据"].items():
            print(f"【{platform.upper()}】")
            print(f"  推荐目的地：{', '.join(data['推荐目的地'])}")
            print(f"  平台特色：{data['特色']}")
            print(f"  适合人群：{data['用户画像']}")
            print()
        
        # 打印AI建议
        if advice["AI智能建议"]:
            print("="*60)
            print("🤖 阿里千问 AI 智能建议：\n")
            print(advice["AI智能建议"])
            print()
        
        print("="*60)
        print(f"⏰ 生成时间：{advice['生成时间']}")
        print("="*60 + "\n")
    
    def generate_html_page(self, user_query: str, output_format: str = "html") -> str:
        """
        生成精美的 HTML 网页（支持两层缓存）
        
        Args:
            user_query: 用户查询
            output_format: 输出格式（html/json）
            
        Returns:
            完整的 HTML 代码或 JSON 数据
        """
        print(f"\n{'='*60}")
        print(f"🎨 生成 HTML 网页模式（两层缓存）")
        print(f"{'='*60}\n")
        
        optimized_prompt = None
        from_cache = False
        
        # 第一层缓存：用户输入 → 优化提示词
        if self.cache_manager:
            cache_result = self.cache_manager.get_optimized_prompt(user_query)
            if cache_result:
                optimized_prompt, similarity = cache_result
                from_cache = True
                print(f"⚡ 第一层缓存命中！跳过提示词优化（相似度：{similarity:.2%}）\n")
        
        # 如果缓存未命中，生成优化提示词
        if not optimized_prompt:
            if self.prompt_optimizer:
                print("📝 正在分析用户需求...")
                info = self.prompt_optimizer.analyze_query(user_query)
                print(f"✅ 需求分析完成")
                print(f"   - 查询类型：{info['查询类型']}")
                print(f"   - 目的地：{info['目的地'] or '未指定'}")
                print(f"   - 天数：{info['天数'] or '未指定'}")
                print(f"   - 人群：{', '.join(info['人群']) if info['人群'] else '未指定'}")
                print()
                
                print("📝 正在优化提示词...")
                optimized_prompt = self.prompt_optimizer.optimize_prompt(user_query)
                print(f"✅ 提示词优化完成（{len(optimized_prompt)} 字符）\n")
            else:
                # 使用默认的 HTML 生成提示词
                print("📝 使用默认提示词模板...\n")
                optimized_prompt = self._build_html_generation_prompt(user_query)
            
            # 保存到第一层缓存
            if self.cache_manager and not from_cache:
                self.cache_manager.set_optimized_prompt(user_query, optimized_prompt)
        
        # 第二层缓存：优化提示词 → AI 结果
        html_content = None
        if self.cache_manager:
            cache_result = self.cache_manager.get_ai_result(optimized_prompt)
            if cache_result:
                html_content, similarity = cache_result
                print(f"⚡ 第二层缓存命中！直接返回结果（相似度：{similarity:.2%}）\n")
                return html_content
        
        # 如果缓存未命中，调用 AI 生成
        if not self.llm:
            return "<html><body><h1>❌ AI 未初始化</h1></body></html>"
        
        print("🤖 正在请求 AI 生成 HTML 网页...")
        print("⏳ 这可能需要 30-60 秒，请耐心等待...\n")
        
        try:
            html_content = self.llm.invoke(optimized_prompt)
            print("✅ HTML 网页生成完成\n")
            
            # 检查是否包含 HTML 标签
            if not html_content.strip().startswith('<!DOCTYPE') and not html_content.strip().startswith('<html'):
                print("⚠️  AI 返回的内容不是完整的 HTML，正在包装...")
                html_content = self._wrap_content_as_html(html_content, user_query)
            
            # 保存到第二层缓存
            if self.cache_manager:
                self.cache_manager.set_ai_result(optimized_prompt, html_content)
            
            return html_content
        except Exception as e:
            print(f"❌ 生成失败：{e}\n")
            return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>生成失败</title>
</head>
<body>
    <h1>❌ 生成失败</h1>
    <p>错误信息：{str(e)}</p>
</body>
</html>"""
    
    def _build_html_generation_prompt(self, user_query: str) -> str:
        """构建 HTML 生成提示词（当没有优化器时使用）"""
        return f"""请根据用户需求创建一个精美的旅游行程网页（完整的 HTML 代码）。

用户需求：{user_query}

## 网页要求

### 1. HTML 结构
- 必须以 <!DOCTYPE html> 开头
- 完整的 HTML5 文档结构
- 响应式设计（移动端友好）
- 所有 CSS 样式内嵌在 <style> 标签中

### 2. 页面内容（必须包含）
- 🎯 页面标题和主题（大标题）
- 📋 行程总览（亮点概述）
- 📆 详细的每日行程（使用表格格式）
  - 每天的时间安排表格
  - 景点名称、门票、开放时间
- 🎫 门票价格汇总表
- 🏨 住宿推荐（3-5 个酒店，含价格）
- 🚗 交通攻略（到达方式、市内交通）
- 💡 实用贴士（10 条以上）
- 💰 预计总费用

### 3. 视觉设计要求
- 配色：中国传统红金色调或现代简约风格
- 布局：清晰的信息层次，卡片式设计
- 字体：大而清晰，适合阅读
- 间距：充足的留白
- 图标：使用 Emoji 增加视觉效果

### 4. 表格格式示例
```html
<table>
    <thead>
        <tr>
            <th>时间</th>
            <th>活动</th>
            <th>详情</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>08:00-10:00</td>
            <td>景点名称</td>
            <td>门票、开放时间、游览要点</td>
        </tr>
    </tbody>
</table>
```

### 5. 地图集成（可选）
如果可以，嵌入 OpenStreetMap 地图标注景点位置

## 重要提示
- 请直接生成完整的 HTML 代码
- 不要包含任何解释性文字
- 确保代码可以直接保存为 .html 文件使用
- 所有信息要准确、详细、实用

请立即生成完整的 HTML 代码："""
    
    def _wrap_content_as_html(self, content: str, title: str) -> str:
        """将普通内容包装为 HTML"""
        return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 20px;
            line-height: 1.8;
        }}
        .container {{
            max-width: 1000px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #d32f2f;
            font-size: 36px;
            margin-bottom: 30px;
            text-align: center;
        }}
        .content {{
            color: #333;
            font-size: 16px;
            line-height: 1.8;
            white-space: pre-wrap;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🌏 {title}</h1>
        <div class="content">{content}</div>
    </div>
</body>
</html>"""
    
    def print_advice(self, advice: Dict):
        """打印建议结果"""
        print(f"\n{'='*60}")
        print(f"📊 综合旅游建议")
        print(f"{'='*60}\n")
        
        # 打印平台数据
        print("🌐 各大旅游平台推荐：\n")
        for platform, data in advice["旅游网站数据"].items():
            print(f"【{platform.upper()}】")
            print(f"  推荐目的地：{', '.join(data['推荐目的地'])}")
            print(f"  平台特色：{data['特色']}")
            print(f"  适合人群：{data['用户画像']}")
            print()
        
        # 打印AI建议
        if advice["AI智能建议"]:
            print("="*60)
            print("🤖 阿里千问 AI 智能建议：\n")
            print(advice["AI智能建议"])
            print()
        
        print("="*60)
        print(f"⏰ 生成时间：{advice['生成时间']}")
        print("="*60 + "\n")


def main():
    """主函数"""
    print("\n" + "🌏"*30)
    print("  智能旅游建议系统")
    print("  Powered by 阿里千问 + 多平台旅游数据")
    print("🌏"*30 + "\n")
    
    # 初始化顾问
    advisor = TravelAdvisor()
    
    # 示例查询
    test_queries = [
        "想去海边度假，放松心情，预算5000元左右",
        "适合带父母去的古城，希望节奏慢一点",
        "寻找小众文艺的地方，适合拍照和发小红书"
    ]
    
    print("💡 示例查询（您可以输入自己的需求）：")
    for i, q in enumerate(test_queries, 1):
        print(f"  {i}. {q}")
    print()
    
    # 交互式输入
    print("请输入您的旅行需求（直接回车使用示例1）：")
    user_input = input(">>> ").strip()
    
    if not user_input:
        user_input = test_queries[0]
        print(f"使用示例：{user_input}\n")
    
    # 获取建议
    advice = advisor.get_travel_advice(user_input)
    
    # 打印结果
    advisor.print_advice(advice)
    
    # 保存结果
    output_file = "travel_advice_result.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(advice, f, ensure_ascii=False, indent=2)
    print(f"📄 详细结果已保存到：{output_file}\n")


if __name__ == "__main__":
    main()



