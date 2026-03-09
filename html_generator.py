#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HTML 网页生成器
将 AI 返回的旅游建议转换为精美的 HTML 网页
"""

import re
from typing import Dict, List, Optional
import json


class HTMLGenerator:
    """HTML 网页生成器"""
    
    def __init__(self):
        """初始化"""
        self.base_template = self._get_base_template()
    
    def generate_itinerary_html(
        self,
        title: str,
        content: str,
        destination: str,
        days: int,
        coordinates: Optional[List[Dict]] = None
    ) -> str:
        """
        生成行程规划 HTML 网页
        
        Args:
            title: 页面标题
            content: AI 生成的内容
            destination: 目的地
            days: 天数
            coordinates: 景点坐标列表
            
        Returns:
            完整的 HTML 代码
        """
        # 解析内容
        parsed = self._parse_itinerary_content(content)
        
        # 生成地图 HTML
        map_html = self._generate_map(coordinates or [])
        
        # 生成每日行程 HTML
        daily_html = self._generate_daily_itinerary(parsed.get("daily_plans", []))
        
        # 生成门票表格 HTML
        tickets_html = self._generate_tickets_table(parsed.get("tickets", []))
        
        # 生成住宿推荐 HTML
        accommodation_html = self._generate_accommodation(parsed.get("hotels", []))
        
        # 生成交通攻略 HTML
        transport_html = self._generate_transport(parsed.get("transport", {}))
        
        # 生成实用贴士 HTML
        tips_html = self._generate_tips(parsed.get("tips", []))
        
        # 组装完整页面
        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        {self._get_itinerary_css()}
    </style>
</head>
<body>
    <div class="container">
        <!-- 页面头部 -->
        <header class="page-header">
            <h1>{title}</h1>
            <p class="subtitle">{destination} · {days}天深度游</p>
            <div class="header-meta">
                <span class="meta-item">📅 {days}天行程</span>
                <span class="meta-item">🎯 精心规划</span>
                <span class="meta-item">♿ 无障碍友好</span>
            </div>
        </header>
        
        <!-- 行程总览 -->
        <section class="overview">
            <h2 class="section-title">📋 行程总览</h2>
            {self._generate_overview(parsed.get("overview", ""))}
        </section>
        
        <!-- 地图 -->
        <section class="map-section">
            <h2 class="section-title">🗺️ 景点地图</h2>
            {map_html}
        </section>
        
        <!-- 每日行程 -->
        <section class="daily-plans">
            <h2 class="section-title">📆 详细行程</h2>
            {daily_html}
        </section>
        
        <!-- 门票汇总 -->
        <section class="tickets-section">
            <h2 class="section-title">🎫 门票价格汇总</h2>
            {tickets_html}
        </section>
        
        <!-- 住宿推荐 -->
        <section class="accommodation-section">
            <h2 class="section-title">🏨 住宿推荐</h2>
            {accommodation_html}
        </section>
        
        <!-- 交通攻略 -->
        <section class="transport-section">
            <h2 class="section-title">🚗 交通攻略</h2>
            {transport_html}
        </section>
        
        <!-- 实用贴士 -->
        <section class="tips-section">
            <h2 class="section-title">💡 实用贴士</h2>
            {tips_html}
        </section>
        
        <!-- 页脚 -->
        <footer class="page-footer">
            <p>🌏 智能旅游建议系统 · AI 生成</p>
            <p>生成时间：{self._get_current_time()}</p>
        </footer>
    </div>
    
    <script>
        {self._get_interactive_js()}
    </script>
</body>
</html>"""
        
        return html
    
    def _parse_itinerary_content(self, content: str) -> Dict:
        """解析 AI 返回的行程内容"""
        # 简化版解析，实际应该更复杂
        return {
            "overview": self._extract_section(content, "总览|概述|亮点"),
            "daily_plans": self._extract_daily_plans(content),
            "tickets": self._extract_tickets(content),
            "hotels": self._extract_hotels(content),
            "transport": self._extract_transport(content),
            "tips": self._extract_tips(content),
        }
    
    def _extract_section(self, content: str, keywords: str) -> str:
        """提取特定章节"""
        # 简化实现
        return ""
    
    def _extract_daily_plans(self, content: str) -> List[Dict]:
        """提取每日行程"""
        # 简化实现
        return []
    
    def _extract_tickets(self, content: str) -> List[Dict]:
        """提取门票信息"""
        # 简化实现
        return []
    
    def _extract_hotels(self, content: str) -> List[Dict]:
        """提取住宿信息"""
        # 简化实现
        return []
    
    def _extract_transport(self, content: str) -> Dict:
        """提取交通信息"""
        # 简化实现
        return {}
    
    def _extract_tips(self, content: str) -> List[str]:
        """提取实用贴士"""
        # 简化实现
        return []
    
    def _generate_map(self, coordinates: List[Dict]) -> str:
        """生成地图 HTML"""
        if not coordinates:
            return '<div class="map-placeholder">地图加载中...</div>'
        
        # 使用 OpenStreetMap
        center_lat = sum(c['lat'] for c in coordinates) / len(coordinates)
        center_lon = sum(c['lon'] for c in coordinates) / len(coordinates)
        
        markers = "&".join([
            f"markers={c['lat']},{c['lon']}"
            for c in coordinates
        ])
        
        return f'''<div class="map-container">
            <iframe
                width="100%"
                height="450"
                frameborder="0"
                scrolling="no"
                marginheight="0"
                marginwidth="0"
                src="https://www.openstreetmap.org/export/embed.html?bbox={center_lon-0.1},{center_lat-0.1},{center_lon+0.1},{center_lat+0.1}&layer=mapnik&marker={center_lat},{center_lon}"
                style="border: 1px solid #ccc; border-radius: 12px;">
            </iframe>
        </div>'''
    
    def _generate_overview(self, overview: str) -> str:
        """生成总览 HTML"""
        return f'<div class="overview-content">{overview or "精彩行程，即将开启！"}</div>'
    
    def _generate_daily_itinerary(self, daily_plans: List[Dict]) -> str:
        """生成每日行程 HTML"""
        if not daily_plans:
            return '<p>行程规划中...</p>'
        
        html = ''
        for i, plan in enumerate(daily_plans, 1):
            html += f'''
            <div class="day-card">
                <div class="day-header">
                    <span class="day-number">Day {i}</span>
                    <h3>{plan.get("theme", f"第{i}天")}</h3>
                </div>
                <div class="day-content">
                    {plan.get("content", "")}
                </div>
            </div>
            '''
        
        return html
    
    def _generate_tickets_table(self, tickets: List[Dict]) -> str:
        """生成门票表格 HTML"""
        if not tickets:
            return '<p>门票信息整理中...</p>'
        
        rows = ''
        for ticket in tickets:
            rows += f'''
            <tr>
                <td>{ticket.get("name", "")}</td>
                <td class="price">{ticket.get("adult_price", "")}</td>
                <td class="price">{ticket.get("senior_price", "")}</td>
                <td>{ticket.get("hours", "")}</td>
                <td>{ticket.get("booking", "")}</td>
            </tr>
            '''
        
        return f'''
        <table class="tickets-table">
            <thead>
                <tr>
                    <th>景点</th>
                    <th>成人票</th>
                    <th>优惠票</th>
                    <th>开放时间</th>
                    <th>预约方式</th>
                </tr>
            </thead>
            <tbody>
                {rows}
            </tbody>
        </table>
        '''
    
    def _generate_accommodation(self, hotels: List[Dict]) -> str:
        """生成住宿推荐 HTML"""
        if not hotels:
            return '<p>住宿推荐整理中...</p>'
        
        html = '<div class="hotel-grid">'
        for hotel in hotels:
            html += f'''
            <div class="hotel-card">
                <h4>{hotel.get("name", "")}</h4>
                <div class="hotel-rating">{"⭐" * hotel.get("stars", 4)}</div>
                <p class="hotel-address">📍 {hotel.get("address", "")}</p>
                <p class="hotel-price">💰 {hotel.get("price", "")}</p>
                <p class="hotel-features">{hotel.get("features", "")}</p>
            </div>
            '''
        html += '</div>'
        
        return html
    
    def _generate_transport(self, transport: Dict) -> str:
        """生成交通攻略 HTML"""
        if not transport:
            return '<p>交通信息整理中...</p>'
        
        return f'''
        <div class="transport-content">
            <h4>🛫 到达方式</h4>
            <p>{transport.get("arrival", "")}</p>
            
            <h4>🚇 市内交通</h4>
            <p>{transport.get("local", "")}</p>
            
            <h4>🚖 打车建议</h4>
            <p>{transport.get("taxi", "")}</p>
        </div>
        '''
    
    def _generate_tips(self, tips: List[str]) -> str:
        """生成实用贴士 HTML"""
        if not tips:
            return '<p>贴士整理中...</p>'
        
        html = '<ul class="tips-list">'
        for tip in tips:
            html += f'<li>{tip}</li>'
        html += '</ul>'
        
        return html
    
    def _get_itinerary_css(self) -> str:
        """获取行程规划页面的 CSS"""
        return """
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            line-height: 1.6;
            color: #333;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .page-header {
            background: linear-gradient(135deg, #d32f2f 0%, #f44336 100%);
            color: white;
            padding: 60px 40px;
            border-radius: 20px;
            text-align: center;
            margin-bottom: 40px;
            box-shadow: 0 10px 40px rgba(211, 47, 47, 0.3);
        }
        
        .page-header h1 {
            font-size: 48px;
            margin-bottom: 15px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }
        
        .subtitle {
            font-size: 20px;
            opacity: 0.95;
            margin-bottom: 20px;
        }
        
        .header-meta {
            display: flex;
            justify-content: center;
            gap: 30px;
            flex-wrap: wrap;
            margin-top: 20px;
        }
        
        .meta-item {
            background: rgba(255,255,255,0.2);
            padding: 8px 20px;
            border-radius: 20px;
            font-size: 14px;
        }
        
        section {
            background: white;
            border-radius: 15px;
            padding: 35px;
            margin-bottom: 30px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        }
        
        .section-title {
            font-size: 28px;
            color: #d32f2f;
            margin-bottom: 25px;
            padding-bottom: 15px;
            border-bottom: 3px solid #ffebee;
        }
        
        .day-card {
            background: #fafafa;
            border-radius: 12px;
            padding: 25px;
            margin-bottom: 25px;
            border-left: 5px solid #d32f2f;
        }
        
        .day-header {
            display: flex;
            align-items: center;
            gap: 15px;
            margin-bottom: 20px;
        }
        
        .day-number {
            background: #d32f2f;
            color: white;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: 600;
            font-size: 14px;
        }
        
        .day-header h3 {
            color: #d32f2f;
            font-size: 22px;
        }
        
        .tickets-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        
        .tickets-table thead {
            background: #d32f2f;
            color: white;
        }
        
        .tickets-table th, .tickets-table td {
            padding: 15px;
            text-align: left;
            border-bottom: 1px solid #eee;
        }
        
        .tickets-table tbody tr:hover {
            background: #ffebee;
        }
        
        .price {
            color: #d32f2f;
            font-weight: 600;
        }
        
        .hotel-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        
        .hotel-card {
            background: #fafafa;
            border-radius: 12px;
            padding: 20px;
            border: 2px solid #ffcdd2;
            transition: transform 0.3s, box-shadow 0.3s;
        }
        
        .hotel-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(211, 47, 47, 0.2);
        }
        
        .hotel-card h4 {
            color: #d32f2f;
            font-size: 18px;
            margin-bottom: 10px;
        }
        
        .hotel-rating {
            margin-bottom: 10px;
            font-size: 16px;
        }
        
        .tips-list {
            list-style: none;
            padding: 0;
        }
        
        .tips-list li {
            background: #fff3e0;
            padding: 15px 20px;
            margin-bottom: 12px;
            border-radius: 8px;
            border-left: 4px solid #ff9800;
            line-height: 1.8;
        }
        
        .map-container {
            width: 100%;
            height: 500px;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        .page-footer {
            text-align: center;
            padding: 40px 20px;
            color: #666;
            font-size: 14px;
        }
        
        @media (max-width: 768px) {
            .page-header h1 { font-size: 32px; }
            .hotel-grid { grid-template-columns: 1fr; }
            .header-meta { flex-direction: column; gap: 10px; }
        }
        """
    
    def _get_interactive_js(self) -> str:
        """获取交互式 JavaScript"""
        return """
        // 平滑滚动
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            });
        });
        
        // 打印功能
        function printPage() {
            window.print();
        }
        """
    
    def _get_current_time(self) -> str:
        """获取当前时间"""
        from datetime import datetime
        return datetime.now().strftime("%Y年%m月%d日 %H:%M")
    
    def _get_base_template(self) -> str:
        """获取基础模板"""
        return "base_template"


# 使用示例
if __name__ == '__main__':
    generator = HTMLGenerator()
    
    # 测试生成
    html = generator.generate_itinerary_html(
        title="慢游北京·孝心之旅",
        content="测试内容",
        destination="北京",
        days=5,
        coordinates=[
            {"name": "天安门", "lat": 39.9054, "lon": 116.3976},
            {"name": "故宫", "lat": 39.9163, "lon": 116.3972},
        ]
    )
    
    # 保存到文件
    with open("test_itinerary.html", "w", encoding="utf-8") as f:
        f.write(html)
    
    print("✅ HTML 网页已生成：test_itinerary.html")
