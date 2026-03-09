#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能旅游建议系统
基于阿里千问和旅游网站数据，提供个性化旅行建议
"""
import os
import json
import time

import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv
from langchain_community.llms import Tongyi
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# 加载环境变量（需提前创建.env文件配置密钥）
load_dotenv()

# 设置中文字体（解决matplotlib中文显示问题）
import platform
import matplotlib.font_manager as fm

def setup_chinese_font():
    """自动检测并设置中文字体"""
    system = platform.system()
    
    if system == "Darwin":  # macOS
        # macOS 系统自带的中文字体（按优先级排序）
        chinese_fonts = [
            "STHeiti",          # 华文黑体（系统可用）
            "Arial Unicode MS", # Arial Unicode MS（系统可用）
            "PingFang SC",      # 苹方-简
            "Heiti SC"          # 黑体-简
        ]
    elif system == "Windows":
        chinese_fonts = [
            "Microsoft YaHei",  # 微软雅黑
            "SimHei",           # 黑体
            "SimSun",           # 宋体
            "KaiTi"             # 楷体
        ]
    else:  # Linux
        chinese_fonts = [
            "WenQuanYi Micro Hei",
            "WenQuanYi Zen Hei",
            "Droid Sans Fallback",
            "DejaVu Sans"
        ]
    
    # 获取系统所有可用字体
    available_fonts = set([f.name for f in fm.fontManager.ttflist])
    
    # 找到第一个可用的中文字体
    for font in chinese_fonts:
        if font in available_fonts:
            plt.rcParams["font.sans-serif"] = [font] + plt.rcParams["font.sans-serif"]
            print(f"✅ 使用中文字体: {font}")
            break
    else:
        print("⚠️  未找到中文字体，图表中文可能显示为方块")
    
    # 解决负号显示问题
    plt.rcParams["axes.unicode_minus"] = False

# 设置中文字体
setup_chinese_font()


class MultiLLMComparisonAgent:
    """多大模型调用智能体，统一封装各模型调用接口"""

    def __init__(self):
        # 初始化各模型客户端
        self.models = {
            "阿里千问": self._init_qwen(),
            "DeepSeek": self._init_deepseek()
        }

    def _init_qwen(self):
        """初始化阿里千问（通义千问）"""
        try:
            return Tongyi(
                model_name="qwen-turbo",
                dashscope_api_key=os.getenv("DASHSCOPE_API_KEY"),
                temperature=0.7
            )
        except Exception as e:
            print(f"阿里千问初始化失败：{e}")
            return None

    def _init_deepseek(self):
        """初始化DeepSeek（使用OpenAI兼容接口）"""
        try:
            api_key = os.getenv("DEEPSEEK_API_KEY")
            if not api_key:
                print("DeepSeek API密钥未配置")
                return None
            return ChatOpenAI(
                model="deepseek-chat",
                openai_api_key=api_key,
                openai_api_base="https://api.deepseek.com/v1",
                temperature=0.7
            )
        except Exception as e:
            print(f"DeepSeek初始化失败：{e}")
            return None

    def run_all_models(self, prompt):
        """统一调用所有模型，返回结果字典"""
        results = {}
        print("开始调用各大模型...")

        # 调用LangChain封装的模型
        for model_name, client in self.models.items():
            if client is None:
                results[model_name] = f"{model_name}客户端初始化失败"
                continue
            try:
                print(f"正在调用 {model_name}...")
                start_time = time.time()
                # 适配不同模型的调用方式
                if model_name == "DeepSeek":
                    # ChatOpenAI 使用消息列表
                    response = client.invoke([HumanMessage(content=prompt)])
                    results[model_name] = response.content
                else:
                    # Tongyi 和 QianfanLLMEndpoint 使用字符串
                    response = client.invoke(prompt)
                    # 确保返回字符串
                    results[model_name] = response if isinstance(response, str) else str(response)
                print(f"{model_name} 调用完成，耗时：{time.time()-start_time:.2f}秒")
            except Exception as e:
                results[model_name] = f"{model_name}调用失败：{str(e)}"

        return results


class LLMResultAnalyzer:
    """模型结果分析器，负责评分和可视化"""

    def __init__(self, results, prompt):
        self.results = results
        self.prompt = prompt
        self.models = list(results.keys())
        # 初始化评分表（5个维度，0-10分）
        self.score_df = pd.DataFrame(
            0,
            index=self.models,
            columns=["准确性", "逻辑性", "丰富度", "速度", "流畅性"]
        )

    def score_manually(self):
        """手动评分（交互式输入）"""
        print("\n===== 开始手动评分（每个维度0-10分）=====")
        for model in self.models:
            print(f"\n【{model}】回答内容：")
            # 截断超长回答，便于查看
            content = self.results[model]
            if len(content) > 500:
                print(content[:500] + "...（内容过长，已截断）")
            else:
                print(content)

            # 循环获取有效评分（防止输入非数字）
            for dimension in self.score_df.columns:
                while True:
                    try:
                        score = int(input(f"请为{model}的{dimension}打分（0-10）："))
                        if 0 <= score <= 10:
                            self.score_df.loc[model, dimension] = score
                            break
                        else:
                            print("请输入0-10之间的整数！")
                    except ValueError:
                        print("输入无效，请输入整数！")

        # 计算总分
        self.score_df["总分"] = self.score_df.sum(axis=1)
        return self.score_df

    def plot_comparison(self):
        """生成对比可视化图表"""
        # 绘制多维度对比柱状图
        fig, ax = plt.subplots(figsize=(12, 7))
        self.score_df.drop("总分", axis=1).plot(
            kind="bar",
            ax=ax,
            width=0.8,
            colormap="Set2"
        )

        # 设置图表样式
        ax.set_title(f"多大模型对比评分\nPrompt：{self.prompt[:30]}...", fontsize=14, pad=20)
        ax.set_xlabel("模型名称", fontsize=12)
        ax.set_ylabel("分数（0-10）", fontsize=12)
        ax.tick_params(axis="x", rotation=0)
        ax.legend(loc="upper right", fontsize=10)
        ax.grid(axis="y", linestyle="--", alpha=0.5)

        # 在柱子上标注总分
        for i, model in enumerate(self.models):
            total_score = self.score_df.loc[model, "总分"]
            ax.text(
                i, 10.2, f"总分：{total_score}",
                ha="center", va="bottom", fontsize=9
            )

        # 保存并显示图表
        plt.tight_layout()
        plt.savefig("llm_comparison_result.png", dpi=300)
        print("\n可视化图表已保存为：llm_comparison_result.png")
        plt.show()


if __name__ == "__main__":
    # 1. 初始化智能体
    agent = MultiLLMComparisonAgent()

    # 2. 输入测试Prompt
    test_prompt = "请解释分布式系统中的 CAP 定理，并说明在实际微服务架构中的应用场景"
    print(f"测试Prompt：{test_prompt}")

    # 3. 调用所有模型
    results = agent.run_all_models(test_prompt)

    # 4. 结果分析与评分
    analyzer = LLMResultAnalyzer(results, test_prompt)
    score_df = analyzer.score_manually()

    # 5. 输出评分结果
    print("\n===== 多模型对比评分表 =====")
    print(score_df.sort_values(by="总分", ascending=False).round(2))

    # 6. 生成可视化图表
    analyzer.plot_comparison()
