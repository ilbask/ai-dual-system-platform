#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能旅游建议系统 - Web 应用
"""
from flask import Flask, render_template, request, jsonify
from travel_advisor import TravelAdvisor, GENSPARK_AVAILABLE
import json
import os

app = Flask(__name__)

# 初始化旅游顾问（根据环境变量决定使用哪个 AI）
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

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/api/advice', methods=['POST'])
def get_advice():
    """获取旅游建议 API"""
    try:
        data = request.get_json()
        query = data.get('query', '')
        
        if not query:
            return jsonify({'error': '请输入旅行需求'}), 400
        
        # 获取建议
        advice = advisor.get_travel_advice(query)
        
        return jsonify(advice)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/examples', methods=['GET'])
def get_examples():
    """获取示例查询"""
    examples = [
        "想去海边度假，放松心情，预算5000元左右",
        "适合带父母去的古城，希望节奏慢一点",
        "寻找小众文艺的地方，适合拍照和发小红书",
        "暑假带孩子去哪玩比较好",
        "预算3000元，3天2夜周边游推荐"
    ]
    return jsonify(examples)

@app.route('/api/ai-info', methods=['GET'])
def get_ai_info():
    """获取当前 AI 引擎信息"""
    ai_info = {
        'use_genspark': USE_GENSPARK,
        'engine_name': 'Genspark AI' if USE_GENSPARK and GENSPARK_AVAILABLE else '阿里千问',
        'model': GENSPARK_MODEL if USE_GENSPARK and GENSPARK_AVAILABLE else 'qwen-turbo'
    }
    return jsonify(ai_info)

@app.route('/api/generate-html', methods=['POST'])
def generate_html():
    """生成 HTML 网页 API"""
    try:
        data = request.get_json()
        query = data.get('query', '')
        
        if not query:
            return jsonify({'error': '请输入旅行需求'}), 400
        
        # 生成 HTML 网页
        html_content = advisor.generate_html_page(query)
        
        return jsonify({
            'html': html_content,
            'query': query
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cache/stats', methods=['GET'])
def get_cache_stats():
    """获取缓存统计信息 API"""
    try:
        if advisor.cache_manager:
            stats = advisor.cache_manager.get_all_stats()
            return jsonify(stats)
        else:
            return jsonify({'error': '缓存未启用'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cache/clear', methods=['POST'])
def clear_cache():
    """清空缓存 API"""
    try:
        if advisor.cache_manager:
            advisor.cache_manager.clear_all()
            return jsonify({'message': '缓存已清空'})
        else:
            return jsonify({'error': '缓存未启用'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🌏 智能旅游建议系统 Web 服务")
    print("="*60)
    
    # 显示 AI 引擎信息
    if USE_GENSPARK and GENSPARK_AVAILABLE:
        print(f"🌟 AI 引擎：Genspark（模型: {GENSPARK_MODEL}）")
    else:
        print("🤖 AI 引擎：阿里千问（模型: qwen-turbo）")
    
    print("📍 访问地址：http://localhost:5001")
    print("🛑 按 Ctrl+C 停止服务")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)

