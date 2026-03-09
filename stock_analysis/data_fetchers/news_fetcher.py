#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
新闻数据获取器
获取国内外财经新闻、宏观经济信息
"""
import requests
import json
from datetime import datetime, timedelta
from typing import Dict, List
import random


class NewsFetcher:
    """新闻数据获取器"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def get_financial_news(self, limit: int = 10) -> List[Dict]:
        """
        获取财经新闻
        
        Args:
            limit: 新闻数量
        
        Returns:
            List[Dict]: 新闻列表
        """
        # 实际使用时可以接入真实的新闻 API
        # 如：新浪财经、东方财富、彭博社、路透社等
        
        news_sources = [
            {
                'title': '央行宣布降准0.5个百分点，释放长期资金约1万亿元',
                'source': '新华社',
                'time': '2小时前',
                'category': '宏观经济',
                'sentiment': 'positive',
                'summary': '中国人民银行决定于近期下调金融机构存款准备金率0.5个百分点，预计释放长期资金约1万亿元，旨在支持实体经济发展。'
            },
            {
                'title': '美联储维持利率不变，暗示今年可能降息',
                'source': '路透社',
                'time': '5小时前',
                'category': '国际金融',
                'sentiment': 'positive',
                'summary': '美联储宣布维持联邦基金利率在5.25%-5.50%区间不变，但会议纪要显示官员们讨论了今年可能降息的时机。'
            },
            {
                'title': 'A股三大指数集体上涨，创业板指涨超2%',
                'source': '东方财富',
                'time': '1小时前',
                'category': '市场动态',
                'sentiment': 'positive',
                'summary': '今日A股三大指数集体收涨，上证指数涨1.2%，深证成指涨1.8%，创业板指涨2.3%，两市成交额超1.2万亿元。'
            },
            {
                'title': '科技股领涨美股，纳指创历史新高',
                'source': 'CNBC',
                'time': '3小时前',
                'category': '国际市场',
                'sentiment': 'positive',
                'summary': '美股三大指数全线上涨，纳斯达克指数涨1.5%创历史新高，科技股表现强劲，AI概念股普遍上涨。'
            },
            {
                'title': '中国12月CPI同比下降0.3%，PPI同比下降2.7%',
                'source': '国家统计局',
                'time': '6小时前',
                'category': '经济数据',
                'sentiment': 'neutral',
                'summary': '国家统计局公布12月份CPI和PPI数据，CPI同比下降0.3%，PPI同比下降2.7%，反映当前经济仍面临一定通缩压力。'
            },
            {
                'title': '新能源汽车板块大涨，多只个股涨停',
                'source': '证券时报',
                'time': '2小时前',
                'category': '行业动态',
                'sentiment': 'positive',
                'summary': '新能源汽车板块今日表现强劲，板块指数上涨5.2%，多只个股涨停，市场对行业前景保持乐观。'
            },
            {
                'title': '欧洲央行维持利率不变，关注通胀走势',
                'source': '彭博社',
                'time': '8小时前',
                'category': '国际金融',
                'sentiment': 'neutral',
                'summary': '欧洲央行宣布维持三大关键利率不变，并表示将继续关注通胀走势，评估未来货币政策调整的必要性。'
            },
            {
                'title': '房地产板块异动拉升，政策预期升温',
                'source': '财联社',
                'time': '4小时前',
                'category': '行业动态',
                'sentiment': 'positive',
                'summary': '房地产板块午后异动拉升，多只地产股涨超5%，市场对房地产支持政策预期升温。'
            },
            {
                'title': '黄金价格突破2100美元，创历史新高',
                'source': '金十数据',
                'time': '1小时前',
                'category': '大宗商品',
                'sentiment': 'positive',
                'summary': '国际黄金价格今日突破2100美元/盎司，创历史新高，避险情绪和降息预期推动金价上涨。'
            },
            {
                'title': '人工智能产业发展迅速，相关概念股受追捧',
                'source': '中国证券报',
                'time': '3小时前',
                'category': '科技创新',
                'sentiment': 'positive',
                'summary': 'AI产业发展迅速，相关上市公司业绩亮眼，AI概念股受到市场追捧，多只个股创新高。'
            }
        ]
        
        # 随机选择并返回指定数量的新闻
        selected_news = random.sample(news_sources, min(limit, len(news_sources)))
        
        # 添加时间戳
        for news in selected_news:
            news['timestamp'] = datetime.now().isoformat()
        
        return selected_news
    
    def get_macro_indicators(self) -> Dict:
        """
        获取宏观经济指标
        
        Returns:
            Dict: 宏观经济指标
        """
        return {
            'domestic': {
                'gdp_growth': 5.2,  # GDP 增速（%）
                'cpi': -0.3,  # CPI 同比（%）
                'ppi': -2.7,  # PPI 同比（%）
                'pmi': 49.0,  # 制造业 PMI
                'unemployment_rate': 5.0,  # 城镇调查失业率（%）
                'money_supply_m2': 9.7,  # M2 同比增速（%）
                'foreign_exchange_reserves': 3.238,  # 外汇储备（万亿美元）
            },
            'international': {
                'us_gdp_growth': 2.5,  # 美国 GDP 增速（%）
                'us_cpi': 3.4,  # 美国 CPI 同比（%）
                'us_unemployment': 3.7,  # 美国失业率（%）
                'us_interest_rate': 5.5,  # 美联储利率（%）
                'euro_gdp_growth': 0.5,  # 欧元区 GDP 增速（%）
                'euro_cpi': 2.9,  # 欧元区 CPI 同比（%）
                'crude_oil': 75.5,  # 原油价格（美元/桶）
                'gold': 2100.0,  # 黄金价格（美元/盎司）
            },
            'market_sentiment': {
                'vix_index': 13.5,  # 恐慌指数
                'put_call_ratio': 0.85,  # 看跌看涨比
                'market_breadth': 'positive',  # 市场广度
                'investor_sentiment': 'optimistic'  # 投资者情绪
            }
        }
    
    def get_stock_related_news(self, stock_code: str, stock_name: str = None) -> List[Dict]:
        """
        获取股票相关新闻
        
        Args:
            stock_code: 股票代码
            stock_name: 股票名称
        
        Returns:
            List[Dict]: 相关新闻列表
        """
        # 模拟股票相关新闻
        news_templates = [
            {
                'title': f'{stock_name or stock_code}发布年度业绩预告，净利润同比增长30%',
                'source': '证券时报',
                'time': '1小时前',
                'category': '公司公告',
                'sentiment': 'positive'
            },
            {
                'title': f'{stock_name or stock_code}获机构集体看好，多家券商上调目标价',
                'source': '财联社',
                'time': '3小时前',
                'category': '机构观点',
                'sentiment': 'positive'
            },
            {
                'title': f'{stock_name or stock_code}主力资金净流入5亿元，北向资金持续加仓',
                'source': '东方财富',
                'time': '2小时前',
                'category': '资金动向',
                'sentiment': 'positive'
            },
            {
                'title': f'{stock_name or stock_code}所属行业景气度提升，公司有望受益',
                'source': '中国证券报',
                'time': '5小时前',
                'category': '行业分析',
                'sentiment': 'positive'
            },
            {
                'title': f'{stock_name or stock_code}技术面突破关键阻力位，后市值得关注',
                'source': '同花顺',
                'time': '4小时前',
                'category': '技术分析',
                'sentiment': 'positive'
            }
        ]
        
        # 随机选择3-5条新闻
        selected = random.sample(news_templates, random.randint(3, 5))
        
        for news in selected:
            news['timestamp'] = datetime.now().isoformat()
            news['stock_code'] = stock_code
        
        return selected


if __name__ == '__main__':
    # 测试
    fetcher = NewsFetcher()
    
    # 测试财经新闻
    print("=== 财经新闻 ===")
    news = fetcher.get_financial_news(5)
    print(json.dumps(news, ensure_ascii=False, indent=2))
    
    # 测试宏观指标
    print("\n=== 宏观经济指标 ===")
    indicators = fetcher.get_macro_indicators()
    print(json.dumps(indicators, ensure_ascii=False, indent=2))
    
    # 测试股票相关新闻
    print("\n=== 股票相关新闻 ===")
    stock_news = fetcher.get_stock_related_news('600519', '贵州茅台')
    print(json.dumps(stock_news, ensure_ascii=False, indent=2))
