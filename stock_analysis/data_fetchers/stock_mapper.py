#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
股票代码映射器
支持股票名称到代码的转换
"""
import re
from typing import Optional, Dict, List, Tuple


class StockMapper:
    """股票代码映射器"""
    
    def __init__(self):
        # A股股票映射表（常见股票）
        self.a_stock_map = {
            # 贵州茅台
            '贵州茅台': '600519',
            '茅台': '600519',
            'maotai': '600519',
            
            # 五粮液
            '五粮液': '000858',
            'wuliangye': '000858',
            
            # 中国平安
            '中国平安': '601318',
            '平安': '601318',
            'pingan': '601318',
            
            # 招商银行
            '招商银行': '600036',
            '招行': '600036',
            'zhaoshang': '600036',
            
            # 平安银行
            '平安银行': '000001',
            
            # 工商银行
            '工商银行': '601398',
            '工行': '601398',
            
            # 建设银行
            '建设银行': '601939',
            '建行': '601939',
            
            # 中国银行
            '中国银行': '601988',
            '中行': '601988',
            
            # 农业银行
            '农业银行': '601288',
            '农行': '601288',
            
            # 比亚迪
            '比亚迪': '002594',
            'byd': '002594',
            
            # 宁德时代
            '宁德时代': '300750',
            'catl': '300750',
            
            # 中国石油
            '中国石油': '601857',
            '中石油': '601857',
            
            # 中国石化
            '中国石化': '600028',
            '中石化': '600028',
            
            # 万科A
            '万科': '000002',
            '万科a': '000002',
            'vanke': '000002',
            
            # 格力电器
            '格力电器': '000651',
            '格力': '000651',
            'gree': '000651',
            
            # 美的集团
            '美的集团': '000333',
            '美的': '000333',
            'midea': '000333',
            
            # 海康威视
            '海康威视': '002415',
            'hikvision': '002415',
            
            # 立讯精密
            '立讯精密': '002475',
            
            # 隆基绿能
            '隆基绿能': '601012',
            '隆基股份': '601012',
            
            # 药明康德
            '药明康德': '603259',
            
            # 迈瑞医疗
            '迈瑞医疗': '300760',
            
            # 中兴通讯
            '中兴通讯': '000063',
            '中兴': '000063',
            
            # 京东方A
            '京东方': '000725',
            '京东方a': '000725',
            'boe': '000725',
            
            # 嘉美包装
            '嘉美包装': '002969',
            '嘉美': '002969',
        }
        
        # 美股股票映射表
        self.us_stock_map = {
            # 苹果
            '苹果': 'AAPL',
            'apple': 'AAPL',
            'aapl': 'AAPL',
            
            # 微软
            '微软': 'MSFT',
            'microsoft': 'MSFT',
            'msft': 'MSFT',
            
            # 谷歌
            '谷歌': 'GOOGL',
            'google': 'GOOGL',
            'googl': 'GOOGL',
            'goog': 'GOOG',
            
            # 亚马逊
            '亚马逊': 'AMZN',
            'amazon': 'AMZN',
            'amzn': 'AMZN',
            
            # 特斯拉
            '特斯拉': 'TSLA',
            'tesla': 'TSLA',
            'tsla': 'TSLA',
            
            # 英伟达
            '英伟达': 'NVDA',
            'nvidia': 'NVDA',
            'nvda': 'NVDA',
            
            # Meta
            'meta': 'META',
            '脸书': 'META',
            'facebook': 'META',
            
            # Netflix
            'netflix': 'NFLX',
            '奈飞': 'NFLX',
            'nflx': 'NFLX',
            
            # 阿里巴巴
            '阿里巴巴': 'BABA',
            '阿里': 'BABA',
            'alibaba': 'BABA',
            'baba': 'BABA',
            
            # 拼多多
            '拼多多': 'PDD',
            'pinduoduo': 'PDD',
            'pdd': 'PDD',
            
            # 京东
            '京东': 'JD',
            'jd': 'JD',
            
            # 百度
            '百度': 'BIDU',
            'baidu': 'BIDU',
            'bidu': 'BIDU',
            
            # 蔚来
            '蔚来': 'NIO',
            'nio': 'NIO',
            
            # 小鹏
            '小鹏': 'XPEV',
            'xpeng': 'XPEV',
            'xpev': 'XPEV',
            
            # 理想
            '理想': 'LI',
            'li': 'LI',
            
            # 迪士尼
            '迪士尼': 'DIS',
            'disney': 'DIS',
            'dis': 'DIS',
            
            # 可口可乐
            '可口可乐': 'KO',
            'coca-cola': 'KO',
            'ko': 'KO',
            
            # 麦当劳
            '麦当劳': 'MCD',
            'mcdonald': 'MCD',
            'mcd': 'MCD',
            
            # 星巴克
            '星巴克': 'SBUX',
            'starbucks': 'SBUX',
            'sbux': 'SBUX',
        }
        
        # 合并所有映射
        self.all_stock_map = {**self.a_stock_map, **self.us_stock_map}
        
        # 创建反向映射（代码到名称）
        self.code_to_name = {}
        for name, code in self.a_stock_map.items():
            if code not in self.code_to_name:
                self.code_to_name[code] = name
        for name, code in self.us_stock_map.items():
            if code not in self.code_to_name:
                self.code_to_name[code] = name
    
    def normalize_input(self, input_str: str) -> str:
        """标准化输入字符串"""
        if not input_str:
            return ''
        # 转小写，去除空格
        return input_str.lower().strip()
    
    def parse_stock_input(self, input_str: str) -> Tuple[Optional[str], Optional[str]]:
        """
        解析股票输入，返回 (股票代码, 股票名称)
        
        Args:
            input_str: 用户输入（可以是代码或名称）
        
        Returns:
            Tuple[Optional[str], Optional[str]]: (股票代码, 股票名称)
        """
        if not input_str:
            return None, None
        
        normalized = self.normalize_input(input_str)
        
        # 情况1: 输入是纯数字（A股代码）
        if input_str.isdigit() and len(input_str) == 6:
            code = input_str
            name = self.code_to_name.get(code, f'{code}股票')
            return code, name
        
        # 情况2: 输入是股票名称或英文名，在映射表中查找
        if normalized in self.all_stock_map:
            code = self.all_stock_map[normalized]
            # 获取标准名称
            standard_name = self.code_to_name.get(code, input_str)
            return code, standard_name
        
        # 情况3: 输入是字母（美股代码）
        if re.match(r'^[A-Za-z]+$', input_str):
            code = input_str.upper()
            name = self.code_to_name.get(code, code)
            return code, name
        
        # 情况4: 模糊匹配股票名称
        for stock_name, stock_code in self.all_stock_map.items():
            if normalized in stock_name or stock_name in normalized:
                return stock_code, stock_name
        
        # 情况5: 无法识别，假设是代码
        return input_str, f'{input_str}股票'
    
    def get_stock_info(self, input_str: str) -> Dict:
        """
        获取股票信息
        
        Args:
            input_str: 用户输入
        
        Returns:
            Dict: 包含代码、名称、市场等信息
        """
        code, name = self.parse_stock_input(input_str)
        
        if not code:
            return {
                'success': False,
                'message': '无法识别的股票输入'
            }
        
        # 判断市场
        if code.isdigit():
            market = 'A股'
            if code.startswith('6'):
                exchange = '上海'
            elif code.startswith('0'):
                exchange = '深圳'
            elif code.startswith('3'):
                exchange = '深圳创业板'
            else:
                exchange = '未知'
        else:
            market = '美股'
            exchange = 'US'
        
        return {
            'success': True,
            'code': code,
            'name': name,
            'market': market,
            'exchange': exchange
        }
    
    def search_stocks(self, keyword: str, limit: int = 10) -> List[Dict]:
        """
        搜索股票
        
        Args:
            keyword: 搜索关键词
            limit: 返回数量限制
        
        Returns:
            List[Dict]: 匹配的股票列表
        """
        if not keyword:
            return []
        
        normalized = self.normalize_input(keyword)
        results = []
        
        for name, code in self.all_stock_map.items():
            if normalized in name or name in normalized or normalized in code.lower():
                market = 'A股' if code.isdigit() else '美股'
                results.append({
                    'code': code,
                    'name': name,
                    'market': market
                })
                
                if len(results) >= limit:
                    break
        
        return results
    
    def get_popular_stocks(self) -> List[Dict]:
        """获取热门股票列表"""
        popular = [
            {'code': '600519', 'name': '贵州茅台', 'market': 'A股'},
            {'code': '000858', 'name': '五粮液', 'market': 'A股'},
            {'code': '601318', 'name': '中国平安', 'market': 'A股'},
            {'code': '600036', 'name': '招商银行', 'market': 'A股'},
            {'code': '000001', 'name': '平安银行', 'market': 'A股'},
            {'code': '002594', 'name': '比亚迪', 'market': 'A股'},
            {'code': '300750', 'name': '宁德时代', 'market': 'A股'},
            {'code': 'AAPL', 'name': '苹果', 'market': '美股'},
            {'code': 'MSFT', 'name': '微软', 'market': '美股'},
            {'code': 'GOOGL', 'name': '谷歌', 'market': '美股'},
            {'code': 'TSLA', 'name': '特斯拉', 'market': '美股'},
            {'code': 'NVDA', 'name': '英伟达', 'market': '美股'},
        ]
        return popular


if __name__ == '__main__':
    # 测试
    mapper = StockMapper()
    
    print("=== 测试股票名称解析 ===")
    test_inputs = [
        '贵州茅台',
        '茅台',
        '600519',
        '苹果',
        'AAPL',
        'apple',
        '比亚迪',
        'Tesla',
        '中国平安',
    ]
    
    for input_str in test_inputs:
        info = mapper.get_stock_info(input_str)
        print(f"\n输入: {input_str}")
        print(f"结果: {info}")
    
    print("\n=== 测试股票搜索 ===")
    results = mapper.search_stocks('银行', limit=5)
    print(f"搜索'银行': {results}")
    
    print("\n=== 热门股票 ===")
    popular = mapper.get_popular_stocks()
    for stock in popular[:5]:
        print(f"{stock['name']} ({stock['code']}) - {stock['market']}")
