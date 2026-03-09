#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI 双系统平台 - 微信小程序后端 API
包含旅游推荐和股票分析两个系统
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from travel_advisor import TravelAdvisor, GENSPARK_AVAILABLE
import json
import os
from datetime import datetime

app = Flask(__name__)
# 启用 CORS，允许小程序跨域请求
CORS(app)

# 初始化旅游顾问
USE_GENSPARK = os.getenv('USE_GENSPARK', 'false').lower() == 'true'
GENSPARK_MODEL = os.getenv('GENSPARK_MODEL', 'gpt-4.1')
ENABLE_CACHE = os.getenv('ENABLE_CACHE', 'true').lower() == 'true'
CACHE_SIMILARITY_THRESHOLD = float(os.getenv('CACHE_SIMILARITY_THRESHOLD', '0.8'))

advisor = TravelAdvisor(
    use_genspark=USE_GENSPARK,
    genspark_model=GENSPARK_MODEL,
    enable_cache=ENABLE_CACHE,
    cache_similarity_threshold=CACHE_SIMILARITY_THRESHOLD
)

# 初始化股票分析器（延迟加载）
stock_analyzer = None

def get_stock_analyzer():
    """获取股票分析器实例（延迟加载）"""
    global stock_analyzer
    if stock_analyzer is None:
        from stock_analysis.analyzers.stock_analyzer import StockAnalyzer
        stock_analyzer = StockAnalyzer()
    return stock_analyzer

# 统一的响应格式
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

@app.route('/api/health', methods=['GET'])
def health_check():
    """健康检查接口"""
    return success_response({
        'status': 'healthy',
        'service': '智能旅游推荐系统',
        'version': '1.0.0'
    })

@app.route('/api/advice', methods=['POST'])
def get_advice():
    """获取旅游建议 API（小程序版本）"""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        
        if not query:
            return error_response('请输入旅行需求')
        
        # 限制查询长度
        if len(query) > 500:
            return error_response('查询内容过长，请控制在500字以内')
        
        # 获取建议
        advice = advisor.get_travel_advice(query)
        
        return success_response(advice, '获取推荐成功')
    
    except Exception as e:
        print(f"获取建议失败: {str(e)}")
        return error_response(f'服务器错误: {str(e)}', 500)

@app.route('/api/examples', methods=['GET'])
def get_examples():
    """获取示例查询"""
    examples = [
        {
            'id': 1,
            'text': '想去海边度假，放松心情，预算5000元左右',
            'tags': ['海边', '度假', '放松']
        },
        {
            'id': 2,
            'text': '适合带父母去的古城，希望节奏慢一点',
            'tags': ['古城', '家庭', '慢节奏']
        },
        {
            'id': 3,
            'text': '寻找小众文艺的地方，适合拍照和发小红书',
            'tags': ['小众', '文艺', '拍照']
        },
        {
            'id': 4,
            'text': '暑假带孩子去哪玩比较好',
            'tags': ['亲子', '暑假', '家庭']
        },
        {
            'id': 5,
            'text': '预算3000元，3天2夜周边游推荐',
            'tags': ['周边游', '短途', '经济']
        }
    ]
    return success_response(examples)

@app.route('/api/ai-info', methods=['GET'])
def get_ai_info():
    """获取当前 AI 引擎信息"""
    ai_info = {
        'use_genspark': USE_GENSPARK,
        'engine_name': 'Genspark AI' if USE_GENSPARK and GENSPARK_AVAILABLE else '阿里千问',
        'model': GENSPARK_MODEL if USE_GENSPARK and GENSPARK_AVAILABLE else 'qwen-turbo',
        'cache_enabled': ENABLE_CACHE,
        'cache_threshold': CACHE_SIMILARITY_THRESHOLD
    }
    return success_response(ai_info)

@app.route('/api/generate-html', methods=['POST'])
def generate_html():
    """生成 HTML 网页 API"""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        
        if not query:
            return error_response('请输入旅行需求')
        
        # 限制查询长度
        if len(query) > 500:
            return error_response('查询内容过长，请控制在500字以内')
        
        # 生成 HTML 网页
        html_content = advisor.generate_html_page(query)
        
        return success_response({
            'html': html_content,
            'query': query
        }, '生成网页成功')
    
    except Exception as e:
        print(f"生成网页失败: {str(e)}")
        return error_response(f'服务器错误: {str(e)}', 500)

@app.route('/api/cache/stats', methods=['GET'])
def get_cache_stats():
    """获取缓存统计信息 API"""
    try:
        if not ENABLE_CACHE:
            return error_response('缓存功能未启用')
        
        if advisor.cache_manager:
            stats = advisor.cache_manager.get_all_stats()
            return success_response(stats, '获取缓存统计成功')
        else:
            return error_response('缓存管理器未初始化')
    
    except Exception as e:
        print(f"获取缓存统计失败: {str(e)}")
        return error_response(f'服务器错误: {str(e)}', 500)

@app.route('/api/cache/clear', methods=['POST'])
def clear_cache():
    """清空缓存 API"""
    try:
        if not ENABLE_CACHE:
            return error_response('缓存功能未启用')
        
        if advisor.cache_manager:
            advisor.cache_manager.clear_all()
            return success_response(None, '缓存已清空')
        else:
            return error_response('缓存管理器未初始化')
    
    except Exception as e:
        print(f"清空缓存失败: {str(e)}")
        return error_response(f'服务器错误: {str(e)}', 500)

# 错误处理
# ==================== 股票分析 API ====================

@app.route('/api/stock/analyze', methods=['POST'])
def analyze_stock():
    """分析股票 API（支持代码或名称）"""
    try:
        data = request.get_json()
        stock_input = data.get('stock_code', '').strip() or data.get('stock_input', '').strip()
        stock_name = data.get('stock_name', '').strip()
        
        if not stock_input:
            return error_response('请输入股票代码或名称')
        
        # 获取股票分析器
        analyzer = get_stock_analyzer()
        
        # 执行分析（支持代码或名称）
        result = analyzer.analyze_stock(stock_input, stock_name or None)
        
        return success_response(result, '分析完成')
    
    except Exception as e:
        print(f"股票分析失败: {e}")
        import traceback
        traceback.print_exc()
        return error_response(f'分析失败: {str(e)}', 500)

@app.route('/api/stock/realtime/<stock_input>', methods=['GET'])
def get_stock_realtime(stock_input):
    """获取股票实时数据 API（支持代码或名称）"""
    try:
        analyzer = get_stock_analyzer()
        data = analyzer.stock_fetcher.get_stock_realtime(stock_input)
        return success_response(data)
    except Exception as e:
        return error_response(f'获取数据失败: {str(e)}', 500)

@app.route('/api/stock/news', methods=['GET'])
def get_stock_news():
    """获取财经新闻 API"""
    try:
        limit = request.args.get('limit', 10, type=int)
        analyzer = get_stock_analyzer()
        news = analyzer.news_fetcher.get_financial_news(limit)
        return success_response(news)
    except Exception as e:
        return error_response(f'获取新闻失败: {str(e)}', 500)

@app.route('/api/stock/search', methods=['GET'])
def search_stocks():
    """搜索股票 API"""
    try:
        from stock_analysis.data_fetchers.stock_mapper import StockMapper
        keyword = request.args.get('keyword', '').strip()
        limit = request.args.get('limit', 10, type=int)
        
        if not keyword:
            return error_response('请输入搜索关键词')
        
        mapper = StockMapper()
        results = mapper.search_stocks(keyword, limit)
        return success_response(results)
    except Exception as e:
        return error_response(f'搜索失败: {str(e)}', 500)

@app.route('/api/international/situation', methods=['GET'])
def get_international_situation_mp():
    """获取国际形势分析 API"""
    try:
        from stock_analysis.data_fetchers.international_analyzer import InternationalAnalyzer
        analyzer = InternationalAnalyzer()
        situation = analyzer.get_international_situation()
        return success_response(situation)
    except Exception as e:
        return error_response(f'获取国际形势失败: {str(e)}', 500)

@app.route('/api/international/news', methods=['GET'])
def get_international_news_mp():
    """获取国际新闻 API"""
    try:
        from stock_analysis.data_fetchers.international_analyzer import InternationalAnalyzer
        limit = request.args.get('limit', 10, type=int)
        analyzer = InternationalAnalyzer()
        news = analyzer.get_international_news(limit)
        return success_response(news)
    except Exception as e:
        return error_response(f'获取国际新闻失败: {str(e)}', 500)

@app.route('/api/stock/popular', methods=['GET'])
def get_popular_stocks():
    """获取热门股票列表"""
    try:
        from stock_analysis.data_fetchers.stock_mapper import StockMapper
        mapper = StockMapper()
        popular = mapper.get_popular_stocks()
        return success_response(popular)
    except:
        # Fallback to static list
        popular = [
            {'code': '600519', 'name': '贵州茅台', 'market': 'A股'},
            {'code': '000858', 'name': '五粮液', 'market': 'A股'},
            {'code': '601318', 'name': '中国平安', 'market': 'A股'},
            {'code': '600036', 'name': '招商银行', 'market': 'A股'},
            {'code': 'AAPL', 'name': '苹果', 'market': '美股'},
            {'code': 'TSLA', 'name': '特斯拉', 'market': '美股'},
        ]
        return success_response(popular)

# ==================== 错误处理 ====================

@app.errorhandler(404)
def not_found(error):
    return error_response('接口不存在', 404)

@app.errorhandler(500)
def internal_error(error):
    return error_response('服务器内部错误', 500)

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🎯 AI 双系统平台 - 微信小程序后端")
    print("="*60)
    print("🌏 旅游推荐系统")
    print("📈 股票分析系统")
    print("="*60)
    
    # 显示 AI 引擎信息
    if USE_GENSPARK and GENSPARK_AVAILABLE:
        print(f"🌟 AI 引擎：Genspark（模型: {GENSPARK_MODEL}）")
    else:
        print("🤖 AI 引擎：阿里千问（模型: qwen-turbo）")
    
    # 显示缓存状态
    if ENABLE_CACHE:
        print(f"⚡ 缓存系统：已启用（相似度阈值: {CACHE_SIMILARITY_THRESHOLD}）")
    else:
        print("⚠️  缓存系统：未启用")
    
    print("📍 API 地址：http://localhost:5001/api")
    print("🛑 按 Ctrl+C 停止服务")
    print("="*60 + "\n")
    
    # 生产环境建议使用 gunicorn 或 uwsgi
    # gunicorn -w 4 -b 0.0.0.0:5001 app_miniprogram:app
    app.run(debug=False, host='0.0.0.0', port=5001)
