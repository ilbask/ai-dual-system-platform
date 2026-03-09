#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
股票分析系统 - Web API
独立的股票分析服务
"""
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import sys
from datetime import datetime

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from stock_analysis.analyzers.stock_analyzer import StockAnalyzer
from stock_analysis.data_fetchers.stock_mapper import StockMapper
from stock_analysis.data_fetchers.international_analyzer import InternationalAnalyzer

app = Flask(__name__)
CORS(app)  # 启用 CORS

# 初始化股票分析器和映射器
print("🚀 初始化股票分析系统...")
analyzer = StockAnalyzer()
mapper = StockMapper()
international_analyzer = InternationalAnalyzer()

def success_response(data, message='success'):
    """成功响应"""
    return jsonify({
        'code': 200,
        'message': message,
        'data': data,
        'timestamp': datetime.now().isoformat()
    })

def error_response(message, code=400):
    """错误响应"""
    return jsonify({
        'code': code,
        'message': message,
        'data': None,
        'timestamp': datetime.now().isoformat()
    }), code

@app.route('/')
def index():
    """股票分析首页"""
    return render_template('stock_analysis.html')

@app.route('/api/stock/analyze', methods=['POST'])
def analyze_stock():
    """分析股票 API（支持代码或名称）"""
    try:
        data = request.get_json()
        stock_input = data.get('stock_code', '').strip() or data.get('stock_input', '').strip()
        stock_name = data.get('stock_name', '').strip()
        
        if not stock_input:
            return error_response('请输入股票代码或名称')
        
        # 解析股票输入
        stock_info = mapper.get_stock_info(stock_input)
        
        if not stock_info['success']:
            return error_response(stock_info['message'])
        
        stock_code = stock_info['code']
        # 如果用户提供了名称，使用用户提供的；否则使用解析出的
        final_name = stock_name if stock_name else stock_info['name']
        
        # 执行分析
        result = analyzer.analyze_stock(stock_code, final_name)
        
        return success_response(result, '分析完成')
    
    except Exception as e:
        print(f"分析失败: {e}")
        import traceback
        traceback.print_exc()
        return error_response(f'分析失败: {str(e)}', 500)

@app.route('/api/stock/realtime/<stock_input>', methods=['GET'])
def get_realtime(stock_input):
    """获取实时数据 API（支持代码或名称）"""
    try:
        data = analyzer.stock_fetcher.get_stock_realtime(stock_input)
        return success_response(data)
    except Exception as e:
        return error_response(f'获取数据失败: {str(e)}', 500)

@app.route('/api/stock/news', methods=['GET'])
def get_news():
    """获取财经新闻 API"""
    try:
        limit = request.args.get('limit', 10, type=int)
        news = analyzer.news_fetcher.get_financial_news(limit)
        return success_response(news)
    except Exception as e:
        return error_response(f'获取新闻失败: {str(e)}', 500)

@app.route('/api/stock/macro', methods=['GET'])
def get_macro():
    """获取宏观指标 API"""
    try:
        indicators = analyzer.news_fetcher.get_macro_indicators()
        return success_response(indicators)
    except Exception as e:
        return error_response(f'获取指标失败: {str(e)}', 500)

@app.route('/api/stock/popular', methods=['GET'])
def get_popular_stocks():
    """获取热门股票列表"""
    popular = mapper.get_popular_stocks()
    return success_response(popular)

@app.route('/api/stock/search', methods=['GET'])
def search_stocks():
    """搜索股票 API"""
    try:
        keyword = request.args.get('keyword', '').strip()
        limit = request.args.get('limit', 10, type=int)
        
        if not keyword:
            return error_response('请输入搜索关键词')
        
        results = mapper.search_stocks(keyword, limit)
        return success_response(results)
    except Exception as e:
        return error_response(f'搜索失败: {str(e)}', 500)

@app.route('/api/international/situation', methods=['GET'])
def get_international_situation():
    """获取国际形势分析 API"""
    try:
        situation = international_analyzer.get_international_situation()
        return success_response(situation)
    except Exception as e:
        return error_response(f'获取国际形势失败: {str(e)}', 500)

@app.route('/api/international/news', methods=['GET'])
def get_international_news():
    """获取国际新闻 API"""
    try:
        limit = request.args.get('limit', 10, type=int)
        news = international_analyzer.get_international_news(limit)
        return success_response(news)
    except Exception as e:
        return error_response(f'获取国际新闻失败: {str(e)}', 500)

# 错误处理
@app.errorhandler(404)
def not_found(error):
    return error_response('接口不存在', 404)

@app.errorhandler(500)
def internal_error(error):
    return error_response('服务器内部错误', 500)

if __name__ == '__main__':
    print("\n" + "="*60)
    print("📈 智能股票分析系统")
    print("="*60)
    print("🤖 AI 引擎：阿里千问")
    print("📊 功能：实时数据 + 新闻分析 + AI 预测")
    print("📍 访问地址：http://localhost:5002")
    print("🛑 按 Ctrl+C 停止服务")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5002)
