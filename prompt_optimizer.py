#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提示词优化器
将用户的简单查询转换为结构化的详细提示词
"""

import re
from typing import Dict, List, Optional
import json


class PromptOptimizer:
    """提示词优化器 - 将简单查询扩展为详细的结构化提示词"""
    
    def __init__(self):
        """初始化提示词模板"""
        self.templates = {
            "行程规划": self._get_itinerary_template(),
            "目的地推荐": self._get_destination_template(),
            "美食攻略": self._get_food_template(),
            "住宿推荐": self._get_accommodation_template(),
        }
    
    def analyze_query(self, user_query: str) -> Dict:
        """
        分析用户查询，提取关键信息
        
        Args:
            user_query: 用户原始输入
            
        Returns:
            提取的结构化信息
        """
        info = {
            "原始查询": user_query,
            "目的地": self._extract_destination(user_query),
            "天数": self._extract_days(user_query),
            "预算": self._extract_budget(user_query),
            "人群": self._extract_audience(user_query),
            "偏好": self._extract_preferences(user_query),
            "特殊需求": self._extract_special_needs(user_query),
            "查询类型": self._detect_query_type(user_query),
        }
        
        return info
    
    def optimize_prompt(self, user_query: str) -> str:
        """
        将用户查询优化为详细的结构化提示词
        
        Args:
            user_query: 用户原始输入
            
        Returns:
            优化后的详细提示词
        """
        # 分析查询
        info = self.analyze_query(user_query)
        
        # 根据查询类型选择模板
        query_type = info["查询类型"]
        
        if query_type == "行程规划":
            return self._build_itinerary_prompt(info)
        elif query_type == "目的地推荐":
            return self._build_destination_prompt(info)
        elif query_type == "美食攻略":
            return self._build_food_prompt(info)
        elif query_type == "住宿推荐":
            return self._build_accommodation_prompt(info)
        else:
            return self._build_general_prompt(info)
    
    def _extract_destination(self, query: str) -> Optional[str]:
        """提取目的地"""
        # 常见城市列表
        cities = [
            '北京', '上海', '杭州', '苏州', '成都', '重庆', '西安', '南京',
            '厦门', '青岛', '大连', '三亚', '丽江', '桂林', '张家界', '黄山',
            '九寨沟', '西藏', '拉萨', '乌鲁木齐', '敦煌', '呼伦贝尔', '云南',
            '广州', '深圳', '武汉', '长沙', '郑州', '济南', '天津', '哈尔滨'
        ]
        
        for city in cities:
            if city in query:
                return city
        
        return None
    
    def _extract_days(self, query: str) -> Optional[int]:
        """提取旅行天数"""
        patterns = [
            r'(\d+)天',
            r'(\d+)日',
            r'(\d+)天\d+夜',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, query)
            if match:
                return int(match.group(1))
        
        return None
    
    def _extract_budget(self, query: str) -> Optional[str]:
        """提取预算"""
        patterns = [
            r'预算[\s\:：]?(\d+[\-~～]\d+)元',
            r'预算[\s\:：]?(\d+)元',
            r'(\d+)元左右',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, query)
            if match:
                return match.group(1) + "元"
        
        return None
    
    def _extract_audience(self, query: str) -> List[str]:
        """提取人群特征"""
        audience = []
        
        keywords = {
            "父母": ["父母", "爸妈", "老人", "长辈"],
            "孩子": ["孩子", "小孩", "儿童", "亲子"],
            "情侣": ["情侣", "恋人", "蜜月", "浪漫"],
            "朋友": ["朋友", "闺蜜", "兄弟"],
            "独自": ["一个人", "独自", "solo"],
        }
        
        for group, words in keywords.items():
            if any(word in query for word in words):
                audience.append(group)
        
        return audience
    
    def _extract_preferences(self, query: str) -> List[str]:
        """提取偏好"""
        preferences = []
        
        keywords = {
            "自然风光": ["海边", "山", "自然", "风景", "湖", "草原"],
            "历史文化": ["古城", "历史", "文化", "古镇", "遗址"],
            "美食": ["美食", "吃", "小吃", "餐厅"],
            "摄影": ["拍照", "摄影", "小红书", "打卡"],
            "休闲": ["放松", "休闲", "度假", "慢游"],
            "冒险": ["刺激", "冒险", "探险", "户外"],
        }
        
        for pref, words in keywords.items():
            if any(word in query for word in words):
                preferences.append(pref)
        
        return preferences
    
    def _extract_special_needs(self, query: str) -> List[str]:
        """提取特殊需求"""
        needs = []
        
        keywords = {
            "无障碍": ["轮椅", "腿脚不便", "行动不便", "无障碍"],
            "慢节奏": ["慢一点", "不累", "轻松", "慢游"],
            "小众": ["小众", "人少", "冷门"],
            "性价比": ["性价比", "便宜", "实惠", "省钱"],
        }
        
        for need, words in keywords.items():
            if any(word in query for word in words):
                needs.append(need)
        
        return needs
    
    def _detect_query_type(self, query: str) -> str:
        """检测查询类型"""
        if any(word in query for word in ["行程", "几天", "天数", "规划", "安排"]):
            return "行程规划"
        elif any(word in query for word in ["住宿", "酒店", "民宿", "住哪"]):
            return "住宿推荐"
        elif any(word in query for word in ["美食", "吃", "餐厅", "小吃"]):
            return "美食攻略"
        else:
            return "目的地推荐"
    
    def _build_itinerary_prompt(self, info: Dict) -> str:
        """构建行程规划提示词"""
        destination = info["目的地"] or "目的地"
        days = info["天数"] or 3
        budget = info["预算"] or "中等预算"
        audience = "、".join(info["人群"]) if info["人群"] else "普通游客"
        preferences = "、".join(info["偏好"]) if info["偏好"] else "综合体验"
        special_needs = info["特殊需求"]
        
        # 构建特殊需求说明
        special_notes = ""
        if "无障碍" in special_needs:
            special_notes += "\n- 必须考虑无障碍设施，所有景点需有轮椅通道"
        if "慢节奏" in special_needs:
            special_notes += "\n- 行程节奏要慢，每天不超过2-3个景点，留足休息时间"
        if "小众" in special_needs:
            special_notes += "\n- 优先推荐小众景点，避开热门拥挤地"
        
        prompt = f"""请创建一个精美的{destination}{days}天旅游行程网页，专门为{audience}设计。

## 核心设计要求
- 视觉风格：现代简约，配色温馨舒适，信息层次清晰
- 必须包含：交互式地图（嵌入 OpenStreetMap iframe），标注每天景点位置
- 页面结构：
  1. 行程总览（亮点概述）
  2. {days}天详细计划（每天含时间表）
  3. 门票价格汇总表
  4. 住宿推荐（3-5个选项）
  5. 交通攻略（机场/高铁站到市区，市内交通）
  6. 实用贴士（特别针对{audience}）
- 响应式设计，手机端友好

## 用户需求分析
- 目的地：{destination}
- 旅行天数：{days}天
- 预算范围：{budget}
- 人群特征：{audience}
- 偏好：{preferences}{special_notes}

## 必须包含的内容

### 每日行程格式（表格形式）
| 时间 | 活动 | 详情 |
|------|------|------|
| 08:00-10:00 | 景点名称 | 门票价格、开放时间、游览要点、交通方式 |
| 10:00-12:00 | 景点名称 | ... |

### 门票汇总表
| 景点 | 成人票 | 优惠票 | 开放时间 | 预约方式 |
|------|--------|--------|----------|---------|
| xxx | ¥xx | ¥xx | xx:xx-xx:xx | 官网/小程序 |

### 住宿推荐
- **酒店名称** ⭐⭐⭐⭐⭐ 地址，特色，价格区间
- 至少3个选项，不同价位

### 交通攻略
- 机场/高铁站到市区的方式和价格
- 市内交通建议（地铁/公交/打车）
- 景点间交通方案

### 实用贴士
- 针对{audience}的特别提醒
- 最佳旅行时间
- 注意事项
- 预计总费用

### 地图坐标
请提供所有景点的经纬度坐标，用于地图标注。

## 输出要求
生成一个完整的 HTML 网页，包含：
1. 完整的 HTML 结构（<!DOCTYPE html>开头）
2. 内嵌 CSS 样式（美观、现代）
3. 交互式地图（OpenStreetMap iframe）
4. 所有数据完整呈现
5. 响应式设计（移动端友好）
6. 可以直接保存为 .html 文件使用

请确保信息准确、实用、详细，特别关注{audience}的需求。"""
        
        return prompt
    
    def _build_destination_prompt(self, info: Dict) -> str:
        """构建目的地推荐提示词"""
        budget = info["预算"] or "中等预算"
        audience = "、".join(info["人群"]) if info["人群"] else "普通游客"
        preferences = "、".join(info["偏好"]) if info["偏好"] else "综合体验"
        
        prompt = f"""请创建一个精美的旅游目的地推荐网页。

## 用户需求
- 人群：{audience}
- 预算：{budget}
- 偏好：{preferences}
- 原始查询：{info["原始查询"]}

## 页面要求
生成一个完整的 HTML 网页，包含：

### 1. 推荐目的地（3-5个）
每个目的地包含：
- 目的地名称和核心亮点
- 推荐理由（为什么适合该人群）
- 最佳旅行时长
- 预算参考（交通+住宿+餐饮+门票）
- 必去景点 TOP 3
- 美食推荐
- 最佳旅行时间
- 精美配图（使用 Unsplash API）

### 2. 对比表格
| 目的地 | 预算 | 天数 | 特色 | 适合人群 |
|--------|------|------|------|---------|
| xxx | ¥xxx | x天 | xxx | xxx |

### 3. 行程建议
每个目的地的简要 3 天行程示例

### 4. 交通指南
- 如何到达各目的地
- 交通方式对比（飞机/高铁/自驾）
- 价格参考

### 5. 实用贴士
- 最佳旅行季节
- 注意事项
- 省钱技巧

## 设计要求
- 视觉风格：现代、清新、旅游主题配色
- 卡片式布局
- 响应式设计
- 交互式元素（可展开/收起）
- 完整的 HTML 文件（可直接使用）

请生成完整的 HTML 代码。"""
        
        return prompt
    
    def _build_food_prompt(self, info: Dict) -> str:
        """构建美食攻略提示词"""
        destination = info["目的地"] or "目的地"
        budget = info["预算"] or "中等预算"
        
        prompt = f"""请创建一个精美的{destination}美食攻略网页。

## 页面内容要求

### 1. 必吃美食 TOP 10
每个美食包含：
- 美食名称和图片
- 特色介绍
- 推荐餐厅（3-5家）
- 人均消费
- 地址和营业时间
- 推荐指数 ⭐⭐⭐⭐⭐

### 2. 美食地图
- 嵌入地图标注所有推荐餐厅
- 按区域分类

### 3. 价格分类
- 高端餐厅（人均¥200+）
- 中档餐厅（人均¥80-200）
- 平价美食（人均¥50以下）

### 4. 特色小吃街
- 推荐 3-5 条美食街
- 营业时间、交通方式

### 5. 用餐时间建议
- 早餐推荐
- 午餐推荐
- 晚餐推荐
- 夜宵推荐

## 设计要求
- 美食主题配色（暖色调）
- 卡片式布局，配图精美
- 响应式设计
- 完整的 HTML 文件

预算参考：{budget}

请生成完整的 HTML 代码。"""
        
        return prompt
    
    def _build_accommodation_prompt(self, info: Dict) -> str:
        """构建住宿推荐提示词"""
        destination = info["目的地"] or "目的地"
        budget = info["预算"] or "中等预算"
        audience = "、".join(info["人群"]) if info["人群"] else "普通游客"
        
        prompt = f"""请创建一个精美的{destination}住宿推荐网页。

## 页面内容要求

### 1. 住宿推荐（按价位分类）
- 豪华酒店（¥1000+/晚）：3-5 个选项
- 舒适酒店（¥500-1000/晚）：3-5 个选项
- 经济酒店（¥200-500/晚）：3-5 个选项
- 特色民宿：3-5 个选项

每个住宿包含：
- 酒店名称和星级
- 地址和交通便利度
- 房型和价格区间
- 核心优势（3-5 条）
- 适合人群
- 预订建议

### 2. 区域推荐
- 推荐 3-5 个最佳住宿区域
- 每个区域的优缺点
- 交通便利度分析

### 3. 住宿地图
- 嵌入地图标注所有推荐酒店
- 标注景点位置作为参考

### 4. 预订攻略
- 最佳预订时间
- 省钱技巧
- 预订平台推荐

## 用户需求
- 人群：{audience}
- 预算：{budget}

## 设计要求
- 酒店主题配色（蓝色/金色）
- 卡片式布局
- 响应式设计
- 完整的 HTML 文件

请生成完整的 HTML 代码。"""
        
        return prompt
    
    def _build_general_prompt(self, info: Dict) -> str:
        """构建通用提示词"""
        destination = info["目的地"] or "相关目的地"
        
        prompt = f"""请根据用户需求提供旅游建议。

## 用户需求
{info["原始查询"]}

## 提取的信息
- 目的地：{destination}
- 天数：{info["天数"] or "未指定"}
- 预算：{info["预算"] or "未指定"}
- 人群：{", ".join(info["人群"]) if info["人群"] else "未指定"}
- 偏好：{", ".join(info["偏好"]) if info["偏好"] else "未指定"}
- 特殊需求：{", ".join(info["特殊需求"]) if info["特殊需求"] else "无"}

## 回答要求
请提供：
1. 推荐的目的地（3-5个）及理由
2. 每个目的地的特色和亮点
3. 预算和时长建议
4. 行程规划建议
5. 实用贴士

请以结构化、易读的格式回答。"""
        
        return prompt
    
    def _get_itinerary_template(self) -> str:
        """行程规划模板"""
        return "itinerary_template"
    
    def _get_destination_template(self) -> str:
        """目的地推荐模板"""
        return "destination_template"
    
    def _get_food_template(self) -> str:
        """美食攻略模板"""
        return "food_template"
    
    def _get_accommodation_template(self) -> str:
        """住宿推荐模板"""
        return "accommodation_template"


# 使用示例
if __name__ == '__main__':
    optimizer = PromptOptimizer()
    
    # 测试用例
    test_queries = [
        "想去北京玩5天，带父母，腿脚不方便",
        "推荐适合情侣的海边度假地，预算5000元",
        "成都美食攻略，3天2夜",
        "杭州住宿推荐，预算500元一晚",
    ]
    
    print("=" * 80)
    print("提示词优化器测试")
    print("=" * 80)
    print()
    
    for query in test_queries:
        print(f"原始查询：{query}")
        print("-" * 80)
        
        # 分析查询
        info = optimizer.analyze_query(query)
        print(f"查询类型：{info['查询类型']}")
        print(f"目的地：{info['目的地']}")
        print(f"天数：{info['天数']}")
        print(f"预算：{info['预算']}")
        print(f"人群：{info['人群']}")
        print(f"偏好：{info['偏好']}")
        print(f"特殊需求：{info['特殊需求']}")
        print()
        
        # 生成优化提示词
        optimized = optimizer.optimize_prompt(query)
        print("优化后的提示词：")
        print(optimized[:300] + "...")
        print()
        print("=" * 80)
        print()
