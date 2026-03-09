#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI 股票分析器
结合实时数据、新闻、宏观信息进行智能分析
"""
import os
import sys
from pathlib import Path
from typing import Dict, List
from datetime import datetime

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
from langchain_community.llms import Tongyi

# 加载环境变量
load_dotenv()

# 导入数据获取器
from stock_analysis.data_fetchers.stock_data import StockDataFetcher
from stock_analysis.data_fetchers.news_fetcher import NewsFetcher
from stock_analysis.data_fetchers.international_analyzer import InternationalAnalyzer


class StockAnalyzer:
    """AI 股票分析器"""
    
    def __init__(self):
        """初始化分析器"""
        # 初始化 AI 模型
        self.llm = Tongyi(
            model_name="qwen-turbo",
            temperature=0.7
        )
        
        # 初始化数据获取器
        self.stock_fetcher = StockDataFetcher()
        self.news_fetcher = NewsFetcher()
        self.international_analyzer = InternationalAnalyzer()
        
        print("✅ AI 股票分析器初始化完成")
    
    def analyze_stock(self, stock_code: str, stock_name: str = None) -> Dict:
        """
        综合分析股票
        
        Args:
            stock_code: 股票代码或名称
            stock_name: 股票名称（可选）
        
        Returns:
            Dict: 分析结果
        """
        print(f"\n🔍 开始分析股票: {stock_code}")
        
        # 1. 获取实时数据（支持代码或名称）
        print("📊 获取实时股票数据...")
        realtime_data = self.stock_fetcher.get_stock_realtime(stock_code, stock_name)
        
        # 2. 获取历史数据
        print("📈 获取历史数据...")
        history_data = self.stock_fetcher.get_stock_history(stock_code, days=30)
        
        # 3. 获取技术指标
        print("📉 计算技术指标...")
        technical_indicators = self.stock_fetcher.get_technical_indicators(stock_code)
        
        # 4. 获取相关新闻
        print("📰 获取相关新闻...")
        stock_news = self.news_fetcher.get_stock_related_news(
            stock_code, 
            stock_name or realtime_data.get('name')
        )
        
        # 5. 获取财经新闻
        print("🌐 获取财经新闻...")
        financial_news = self.news_fetcher.get_financial_news(limit=5)
        
        # 6. 获取宏观指标
        print("📊 获取宏观经济指标...")
        macro_indicators = self.news_fetcher.get_macro_indicators()
        
        # 7. 获取国际形势分析
        print("🌍 分析国际形势...")
        international_situation = self.international_analyzer.get_international_situation()
        international_news = self.international_analyzer.get_international_news(limit=5)
        
        # 8. AI 分析（增强版，包含国际形势）
        print("🤖 AI 智能分析中（含国际形势）...")
        ai_analysis = self._generate_ai_analysis(
            realtime_data,
            history_data,
            technical_indicators,
            stock_news,
            financial_news,
            macro_indicators,
            international_situation,
            international_news
        )
        
        # 9. 生成交易建议
        print("💡 生成交易建议...")
        trading_suggestion = self._generate_trading_suggestion(
            realtime_data,
            technical_indicators,
            ai_analysis
        )
        
        # 组装结果
        result = {
            'stock_info': realtime_data,
            'technical_indicators': technical_indicators,
            'stock_news': stock_news,
            'financial_news': financial_news[:3],  # 只返回前3条
            'macro_indicators': macro_indicators,
            'international_situation': {
                'geopolitical': international_situation['geopolitical'],
                'economic_trends': international_situation['economic_trends']['key_trends'][:3],
                'trade_relations': international_situation['trade_relations']['major_agreements'][:2],
                'currency_markets': international_situation['currency_markets']['major_currencies'],
                'global_markets': international_situation['global_markets'],
                'risk_assessment': international_situation['risk_assessment']
            },
            'international_news': international_news[:3],
            'ai_analysis': ai_analysis,
            'trading_suggestion': trading_suggestion,
            'analysis_time': datetime.now().isoformat()
        }
        
        print("✅ 分析完成！")
        return result
    
    def _generate_ai_analysis(
        self,
        realtime_data: Dict,
        history_data: List[Dict],
        technical_indicators: Dict,
        stock_news: List[Dict],
        financial_news: List[Dict],
        macro_indicators: Dict,
        international_situation: Dict = None,
        international_news: List[Dict] = None
    ) -> str:
        """生成 AI 分析（增强版，包含国际形势）"""
        
        # 格式化国际形势信息
        intl_info = ""
        if international_situation:
            intl_info = f"""

## 国际形势分析

### 地缘政治
{self._format_geopolitical(international_situation.get('geopolitical', []))}

### 全球经济趋势
- 全球GDP增长: {international_situation['economic_trends']['growth_outlook']['global']['rate']}%
- 发达国家: {international_situation['economic_trends']['growth_outlook']['developed']['rate']}%
- 新兴市场: {international_situation['economic_trends']['growth_outlook']['emerging']['rate']}%

主要趋势：
{self._format_economic_trends(international_situation['economic_trends']['key_trends'][:3])}

### 国际贸易
{self._format_trade_relations(international_situation.get('trade_relations', {}))}

### 全球市场表现
- 美股: {international_situation['global_markets']['us_markets']['description']}
- 欧股: {international_situation['global_markets']['european_markets']['description']}
- 亚股: {international_situation['global_markets']['asian_markets']['description']}

### 风险与机遇
整体风险水平: {international_situation['risk_assessment']['overall_risk_level']}

主要风险:
{self._format_risks(international_situation['risk_assessment']['risk_factors'][:2])}

投资机会:
{self._format_opportunities(international_situation['risk_assessment']['opportunities'][:2])}
"""
        
        # 格式化国际新闻
        intl_news = ""
        if international_news:
            intl_news = f"""

## 国际重要新闻
{self._format_international_news(international_news[:3])}
"""
        
        # 构建提示词
        prompt = f"""
你是一位资深的股票分析师，请根据以下信息对股票进行全面分析：

## 股票基本信息
- 股票代码：{realtime_data['code']}
- 股票名称：{realtime_data['name']}
- 当前价格：{realtime_data['current_price']} 元
- 涨跌幅：{realtime_data['change_percent']}%
- 成交量：{realtime_data['volume']} 手
- 成交额：{realtime_data['amount']/100000000:.2f} 亿元

## 技术指标
- MA5: {technical_indicators['ma5']}
- MA10: {technical_indicators['ma10']}
- MA20: {technical_indicators['ma20']}
- RSI: {technical_indicators['rsi']}
- MACD: {technical_indicators['macd']}
- 量比: {technical_indicators['volume_ratio']}
- 换手率: {technical_indicators['turnover_rate']}%

## 相关新闻
{self._format_news(stock_news[:3])}

## 市场环境
{self._format_financial_news(financial_news[:3])}

## 宏观经济
- 国内 GDP 增速: {macro_indicators['domestic']['gdp_growth']}%
- CPI: {macro_indicators['domestic']['cpi']}%
- PMI: {macro_indicators['domestic']['pmi']}
- 美联储利率: {macro_indicators['international']['us_interest_rate']}%
{intl_info}
{intl_news}

请从以下几个方面进行深度分析：
1. 技术面分析（趋势、支撑位、压力位）
2. 基本面分析（结合新闻和宏观环境）
3. 资金面分析（成交量、换手率）
4. 国际形势影响（地缘政治、全球经济、贸易关系对该股票的影响）
5. 风险提示（包括国际风险因素）
6. 综合评价

请用专业但易懂的语言，给出客观、全面的分析。特别关注国际形势对该股票的潜在影响。
"""
        
        try:
            analysis = self.llm.invoke(prompt)
            return analysis
        except Exception as e:
            print(f"AI 分析失败: {e}")
            return self._generate_fallback_analysis(realtime_data, technical_indicators)
    
    def _generate_trading_suggestion(
        self,
        realtime_data: Dict,
        technical_indicators: Dict,
        ai_analysis: str
    ) -> Dict:
        """生成交易建议"""
        
        # 简单的规则引擎（实际应该更复杂）
        score = 0
        reasons = []
        
        # 技术指标评分
        if technical_indicators['rsi'] < 30:
            score += 2
            reasons.append("RSI 超卖，可能反弹")
        elif technical_indicators['rsi'] > 70:
            score -= 2
            reasons.append("RSI 超买，注意回调风险")
        
        if technical_indicators['macd'] > 0:
            score += 1
            reasons.append("MACD 金叉，趋势向好")
        else:
            score -= 1
            reasons.append("MACD 死叉，趋势偏弱")
        
        # 均线评分
        current_price = realtime_data['current_price']
        if current_price > technical_indicators['ma5'] > technical_indicators['ma10']:
            score += 1
            reasons.append("价格站上短期均线")
        
        # 成交量评分
        if technical_indicators['volume_ratio'] > 1.5:
            score += 1
            reasons.append("成交量放大，资金关注度高")
        
        # 涨跌幅评分
        change_percent = realtime_data['change_percent']
        if -3 < change_percent < 3:
            score += 0.5
            reasons.append("价格波动温和")
        
        # 生成建议
        if score >= 3:
            action = "买入"
            confidence = "较高"
            color = "success"
        elif score >= 1:
            action = "观望"
            confidence = "中等"
            color = "warning"
        else:
            action = "谨慎"
            confidence = "较低"
            color = "danger"
        
        return {
            'action': action,
            'confidence': confidence,
            'score': score,
            'reasons': reasons,
            'color': color,
            'stop_loss': round(current_price * 0.95, 2),  # 止损价
            'take_profit': round(current_price * 1.10, 2),  # 止盈价
            'position_suggestion': '建议仓位不超过30%' if action == '买入' else '控制仓位或观望'
        }
    
    def _format_news(self, news_list: List[Dict]) -> str:
        """格式化新闻"""
        formatted = []
        for i, news in enumerate(news_list, 1):
            formatted.append(f"{i}. {news['title']} ({news['source']}, {news['time']})")
        return '\n'.join(formatted)
    
    def _format_financial_news(self, news_list: List[Dict]) -> str:
        """格式化财经新闻"""
        formatted = []
        for i, news in enumerate(news_list, 1):
            formatted.append(f"{i}. {news['title']} - {news['summary']}")
        return '\n'.join(formatted)
    
    def _format_geopolitical(self, events: List[Dict]) -> str:
        """格式化地缘政治事件"""
        formatted = []
        for event in events:
            impact_emoji = "✅" if event['impact'] == 'positive' else "⚠️" if event['impact'] == 'neutral' else "❌"
            formatted.append(f"{impact_emoji} {event['event']}")
            formatted.append(f"   影响: {event['description']}")
            formatted.append(f"   相关板块: {', '.join(event['affected_sectors'])}")
        return '\n'.join(formatted)
    
    def _format_economic_trends(self, trends: List[Dict]) -> str:
        """格式化经济趋势"""
        formatted = []
        for trend in trends:
            formatted.append(f"• {trend['trend']}: {trend['description']}")
        return '\n'.join(formatted)
    
    def _format_trade_relations(self, trade: Dict) -> str:
        """格式化贸易关系"""
        formatted = []
        if 'china_us_trade' in trade:
            formatted.append(f"- 中美贸易: {trade['china_us_trade']['status']} - {trade['china_us_trade']['impact']}")
        if 'major_agreements' in trade:
            for agreement in trade['major_agreements'][:2]:
                formatted.append(f"- {agreement['name']}: {agreement['impact']}")
        return '\n'.join(formatted)
    
    def _format_risks(self, risks: List[Dict]) -> str:
        """格式化风险因素"""
        formatted = []
        for risk in risks:
            formatted.append(f"• {risk['category']} (风险等级: {risk['level']}): {risk['impact']}")
        return '\n'.join(formatted)
    
    def _format_opportunities(self, opportunities: List[Dict]) -> str:
        """格式化投资机会"""
        formatted = []
        for opp in opportunities:
            formatted.append(f"• {opp['area']}: {opp['description']}")
            formatted.append(f"  相关板块: {', '.join(opp['sectors'])}")
        return '\n'.join(formatted)
    
    def _format_international_news(self, news_list: List[Dict]) -> str:
        """格式化国际新闻"""
        formatted = []
        for i, news in enumerate(news_list, 1):
            impact_emoji = "📈" if news['impact'] == 'positive' else "📊" if news['impact'] == 'neutral' else "📉"
            formatted.append(f"{i}. {impact_emoji} {news['title']}")
            formatted.append(f"   来源: {news['source']} | 区域: {news['region']}")
            formatted.append(f"   影响: {news['description']}")
        return '\n'.join(formatted)
    
    def _generate_fallback_analysis(self, realtime_data: Dict, technical_indicators: Dict) -> str:
        """生成备用分析（当 AI 调用失败时）"""
        return f"""
## 技术面分析
当前股价 {realtime_data['current_price']} 元，日内涨跌幅 {realtime_data['change_percent']}%。
从技术指标来看，RSI 为 {technical_indicators['rsi']}，处于{'超买' if technical_indicators['rsi'] > 70 else '超卖' if technical_indicators['rsi'] < 30 else '正常'}区间。
MACD 指标为 {technical_indicators['macd']}，显示{'多头' if technical_indicators['macd'] > 0 else '空头'}趋势。

## 资金面分析
成交量 {realtime_data['volume']} 手，量比 {technical_indicators['volume_ratio']}，
换手率 {technical_indicators['turnover_rate']}%，资金活跃度{'较高' if technical_indicators['volume_ratio'] > 1.5 else '一般'}。

## 综合评价
建议投资者关注市场整体走势和相关新闻，做好风险控制。
"""


if __name__ == '__main__':
    # 测试
    analyzer = StockAnalyzer()
    
    # 分析股票
    result = analyzer.analyze_stock('600519', '贵州茅台')
    
    print("\n" + "="*60)
    print("📊 分析结果")
    print("="*60)
    print(f"\n股票信息: {result['stock_info']['name']} ({result['stock_info']['code']})")
    print(f"当前价格: {result['stock_info']['current_price']} 元")
    print(f"涨跌幅: {result['stock_info']['change_percent']}%")
    print(f"\n交易建议: {result['trading_suggestion']['action']}")
    print(f"信心度: {result['trading_suggestion']['confidence']}")
    print(f"理由: {', '.join(result['trading_suggestion']['reasons'])}")
    print(f"\nAI 分析:\n{result['ai_analysis']}")
