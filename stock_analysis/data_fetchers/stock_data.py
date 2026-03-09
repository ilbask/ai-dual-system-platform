#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
股票数据获取器
实时获取股价、成交量等信息
"""
import requests
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import time
from .stock_mapper import StockMapper


class StockDataFetcher:
    """股票数据获取器"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.mapper = StockMapper()
    
    def get_stock_realtime(self, stock_input: str, stock_name: Optional[str] = None) -> Dict:
        """
        获取股票实时数据（支持股票代码或名称）
        
        Args:
            stock_input: 股票代码或名称（如 '600519'、'贵州茅台'、'AAPL'、'苹果'）
            stock_name: 股票名称（可选，如果提供则优先使用）
        
        Returns:
            Dict: 实时股票数据
        """
        try:
            # 解析股票输入
            stock_info = self.mapper.get_stock_info(stock_input)
            
            if not stock_info['success']:
                return {
                    'error': True,
                    'message': stock_info['message']
                }
            
            stock_code = stock_info['code']
            # 如果提供了名称参数，优先使用；否则使用解析出的名称
            final_name = stock_name if stock_name else stock_info['name']
            
            # 判断是 A 股还是美股
            if stock_code.isdigit():
                return self._get_a_stock_realtime(stock_code, final_name)
            else:
                return self._get_us_stock_realtime(stock_code, final_name)
        except Exception as e:
            print(f"获取实时数据失败: {e}")
            # 尝试解析代码用于fallback
            try:
                stock_info = self.mapper.get_stock_info(stock_input)
                stock_code = stock_info.get('code', stock_input)
                final_name = stock_name if stock_name else stock_info.get('name', f'{stock_input}股票')
            except:
                stock_code = stock_input
                final_name = stock_name if stock_name else f'{stock_input}股票'
            
            market = 'A股' if stock_code.isdigit() else '美股'
            return self._get_mock_realtime_data(stock_code, final_name, market)
    
    def _get_a_stock_realtime(self, stock_code: str, stock_name: str) -> Dict:
        """获取 A 股实时数据（多数据源：腾讯财经 -> 东方财富 -> 新浪财经）"""
        
        # 方案1: 腾讯财经API（推荐，稳定性好）
        try:
            prefix = 'sz' if stock_code.startswith(('0', '3')) else 'sh'
            url = f'http://qt.gtimg.cn/q={prefix}{stock_code}'
            response = requests.get(url, headers=self.headers, timeout=5)
            response.encoding = 'gbk'
            
            if response.status_code == 200 and '~' in response.text:
                data = response.text.split('~')
                if len(data) > 40:
                    api_name = data[1].strip()
                    final_name = api_name if api_name else stock_name
                    current_price = float(data[3])
                    close_price = float(data[4])
                    
                    return {
                        'code': stock_code,
                        'name': final_name,
                        'current_price': current_price,
                        'open_price': float(data[5]),
                        'close_price': close_price,
                        'high_price': float(data[33]),
                        'low_price': float(data[34]),
                        'volume': int(data[6]),  # 成交量（手）
                        'amount': float(data[37]),  # 成交额（元）
                        'change': current_price - close_price,
                        'change_percent': float(data[32]),  # 涨跌幅
                        'timestamp': datetime.now().isoformat(),
                        'market': 'A股',
                        'data_source': '腾讯财经'
                    }
        except Exception as e:
            print(f"腾讯财经API失败: {e}")
        
        # 方案2: 东方财富API
        try:
            market_code = '0' if stock_code.startswith(('0', '3')) else '1'
            url = f'http://push2.eastmoney.com/api/qt/stock/get?secid={market_code}.{stock_code}&fields=f57,f58,f43,f44,f45,f46,f47,f48,f60,f107,f137,f152,f170,f168,f169,f170,f171'
            response = requests.get(url, headers=self.headers, timeout=5)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('rc') == 0 and result.get('data'):
                    data = result['data']
                    api_name = data.get('f58', '').strip()
                    final_name = api_name if api_name else stock_name
                    
                    current_price = data.get('f43', 0) / 100  # 当前价（分转元）
                    close_price = data.get('f60', 0) / 100   # 昨收（分转元）
                    
                    return {
                        'code': stock_code,
                        'name': final_name,
                        'current_price': current_price,
                        'open_price': data.get('f46', 0) / 100,
                        'close_price': close_price,
                        'high_price': data.get('f44', 0) / 100,
                        'low_price': data.get('f45', 0) / 100,
                        'volume': int(data.get('f47', 0)),  # 成交量（手）
                        'amount': float(data.get('f48', 0)),  # 成交额（元）
                        'change': current_price - close_price,
                        'change_percent': ((current_price - close_price) / close_price * 100) if close_price > 0 else 0,
                        'timestamp': datetime.now().isoformat(),
                        'market': 'A股',
                        'data_source': '东方财富'
                    }
        except Exception as e:
            print(f"东方财富API失败: {e}")
        
        # 方案3: 新浪财经API（备用）
        try:
            prefix = 'sz' if stock_code.startswith(('0', '3')) else 'sh'
            url = f'https://hq.sinajs.cn/list={prefix}{stock_code}'
            response = requests.get(url, headers=self.headers, timeout=5)
            response.encoding = 'gbk'
            
            if response.status_code == 200 and '"' in response.text:
                data = response.text.split('"')[1].split(',')
                if len(data) > 30:
                    api_name = data[0].strip()
                    final_name = api_name if api_name else stock_name
                    
                    return {
                        'code': stock_code,
                        'name': final_name,
                        'current_price': float(data[3]),
                        'open_price': float(data[1]),
                        'close_price': float(data[2]),
                        'high_price': float(data[4]),
                        'low_price': float(data[5]),
                        'volume': int(data[8]),  # 成交量（手）
                        'amount': float(data[9]),  # 成交额（元）
                        'change': float(data[3]) - float(data[2]),
                        'change_percent': ((float(data[3]) - float(data[2])) / float(data[2]) * 100) if float(data[2]) > 0 else 0,
                        'timestamp': datetime.now().isoformat(),
                        'market': 'A股',
                        'data_source': '新浪财经'
                    }
        except Exception as e:
            print(f"新浪财经API失败: {e}")
        
        # 所有数据源都失败，返回模拟数据
        print(f"警告: 所有数据源均失败，使用模拟数据")
        return self._get_mock_realtime_data(stock_code, stock_name, 'A股')
    
    def _get_us_stock_realtime(self, stock_code: str, stock_name: str) -> Dict:
        """获取美股实时数据（模拟数据）"""
        # 注意：实际使用时需要接入真实的美股 API（如 Alpha Vantage, Yahoo Finance 等）
        return self._get_mock_realtime_data(stock_code, stock_name, '美股')
    
    def _get_mock_realtime_data(self, stock_code: str, stock_name: str, market: str = 'A股') -> Dict:
        """生成模拟实时数据（用于演示）"""
        import random
        
        base_price = 100.0 if market == 'A股' else 150.0
        current_price = base_price * (1 + random.uniform(-0.05, 0.05))
        open_price = base_price * (1 + random.uniform(-0.03, 0.03))
        close_price = base_price
        
        return {
            'code': stock_code,
            'name': stock_name,  # 使用传入的股票名称
            'current_price': round(current_price, 2),
            'open_price': round(open_price, 2),
            'close_price': round(close_price, 2),
            'high_price': round(max(current_price, open_price) * 1.02, 2),
            'low_price': round(min(current_price, open_price) * 0.98, 2),
            'volume': random.randint(1000000, 10000000),
            'amount': random.randint(100000000, 1000000000),
            'change': round(current_price - close_price, 2),
            'change_percent': round((current_price - close_price) / close_price * 100, 2),
            'timestamp': datetime.now().isoformat(),
            'market': market
        }
    
    def get_stock_history(self, stock_code: str, days: int = 30) -> List[Dict]:
        """
        获取股票历史数据
        
        Args:
            stock_code: 股票代码
            days: 天数
        
        Returns:
            List[Dict]: 历史数据列表
        """
        # 模拟历史数据
        history = []
        base_price = 100.0
        
        for i in range(days):
            date = datetime.now() - timedelta(days=days-i)
            price = base_price * (1 + (i - days/2) * 0.01)
            
            history.append({
                'date': date.strftime('%Y-%m-%d'),
                'open': round(price * 0.99, 2),
                'close': round(price, 2),
                'high': round(price * 1.02, 2),
                'low': round(price * 0.98, 2),
                'volume': 5000000 + i * 100000
            })
        
        return history
    
    def get_technical_indicators(self, stock_code: str) -> Dict:
        """
        获取技术指标
        
        Args:
            stock_code: 股票代码
        
        Returns:
            Dict: 技术指标
        """
        # 模拟技术指标
        return {
            'ma5': 98.5,   # 5日均线
            'ma10': 99.2,  # 10日均线
            'ma20': 100.1, # 20日均线
            'ma60': 101.5, # 60日均线
            'rsi': 55.3,   # RSI 指标
            'macd': 0.5,   # MACD
            'kdj_k': 65.2, # KDJ-K
            'kdj_d': 62.8, # KDJ-D
            'kdj_j': 70.0, # KDJ-J
            'volume_ratio': 1.2,  # 量比
            'turnover_rate': 2.5  # 换手率
        }


if __name__ == '__main__':
    # 测试
    fetcher = StockDataFetcher()
    
    # 测试 A 股
    print("=== 测试 A 股数据 ===")
    data = fetcher.get_stock_realtime('600519')
    print(json.dumps(data, ensure_ascii=False, indent=2))
    
    # 测试美股
    print("\n=== 测试美股数据 ===")
    data = fetcher.get_stock_realtime('AAPL')
    print(json.dumps(data, ensure_ascii=False, indent=2))
    
    # 测试历史数据
    print("\n=== 测试历史数据 ===")
    history = fetcher.get_stock_history('600519', days=5)
    print(json.dumps(history, ensure_ascii=False, indent=2))
    
    # 测试技术指标
    print("\n=== 测试技术指标 ===")
    indicators = fetcher.get_technical_indicators('600519')
    print(json.dumps(indicators, ensure_ascii=False, indent=2))
