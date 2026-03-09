#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试中文字体显示
"""
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import platform

def setup_chinese_font():
    """自动检测并设置中文字体"""
    system = platform.system()
    
    if system == "Darwin":  # macOS
        chinese_fonts = [
            "STHeiti",
            "Arial Unicode MS",
            "PingFang SC",
            "Heiti SC"
        ]
    elif system == "Windows":
        chinese_fonts = [
            "Microsoft YaHei",
            "SimHei",
            "SimSun",
            "KaiTi"
        ]
    else:  # Linux
        chinese_fonts = [
            "WenQuanYi Micro Hei",
            "WenQuanYi Zen Hei",
            "Droid Sans Fallback",
            "DejaVu Sans"
        ]
    
    available_fonts = set([f.name for f in fm.fontManager.ttflist])
    
    for font in chinese_fonts:
        if font in available_fonts:
            plt.rcParams["font.sans-serif"] = [font] + plt.rcParams["font.sans-serif"]
            print(f"✅ 使用中文字体: {font}")
            return font
    
    print("⚠️  未找到中文字体")
    return None

# 设置字体
setup_chinese_font()
plt.rcParams["axes.unicode_minus"] = False

# 创建测试图表
fig, ax = plt.subplots(figsize=(10, 6))

# 测试数据
models = ["阿里千问", "文心一言", "DeepSeek", "腾讯混元", "字节豆包"]
scores = [8, 7, 9, 6, 7]

# 绘制柱状图
bars = ax.bar(models, scores, color=['#66c2a5', '#fc8d62', '#8da0cb', '#e78ac3', '#a6d854'])

# 设置标题和标签
ax.set_title("多大模型对比测试 - 中文字体显示测试", fontsize=16, pad=20)
ax.set_xlabel("模型名称", fontsize=14)
ax.set_ylabel("分数（0-10）", fontsize=14)
ax.set_ylim(0, 10)

# 在柱子上显示数值
for i, (bar, score) in enumerate(zip(bars, scores)):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{score}分',
            ha='center', va='bottom', fontsize=12)

# 添加网格
ax.grid(axis='y', linestyle='--', alpha=0.3)

# 保存图表
plt.tight_layout()
output_file = "font_test_result.png"
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"\n✅ 测试图表已保存: {output_file}")
print("请查看图片，确认中文是否正常显示")

# 显示图表
plt.show()

