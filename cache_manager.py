#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
两层缓存管理器
- 第一层：用户输入 → 优化后的提示词
- 第二层：优化后的提示词 → AI 输出结果
使用向量数据库实现语义相似度匹配（80% 阈值）
"""

import os
import json
import hashlib
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import pickle


class VectorCache:
    """向量缓存基类"""
    
    def __init__(self, cache_dir: str, cache_name: str, similarity_threshold: float = 0.8):
        """
        初始化向量缓存
        
        Args:
            cache_dir: 缓存目录
            cache_name: 缓存名称
            similarity_threshold: 相似度阈值（默认 0.8）
        """
        self.cache_dir = cache_dir
        self.cache_name = cache_name
        self.similarity_threshold = similarity_threshold
        self.cache_file = os.path.join(cache_dir, f"{cache_name}.json")
        self.vector_file = os.path.join(cache_dir, f"{cache_name}_vectors.pkl")
        
        # 创建缓存目录
        os.makedirs(cache_dir, exist_ok=True)
        
        # 加载缓存
        self.cache_data = self._load_cache()
        self.vectors = self._load_vectors()
        
        # 统计信息
        self.stats = {
            "hits": 0,
            "misses": 0,
            "total_queries": 0,
        }
    
    def _load_cache(self) -> Dict:
        """加载缓存数据"""
        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"⚠️  加载缓存失败：{e}")
                return {}
        return {}
    
    def _save_cache(self):
        """保存缓存数据"""
        try:
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                json.dump(self.cache_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️  保存缓存失败：{e}")
    
    def _load_vectors(self) -> Dict:
        """加载向量数据"""
        if os.path.exists(self.vector_file):
            try:
                with open(self.vector_file, 'rb') as f:
                    return pickle.load(f)
            except Exception as e:
                print(f"⚠️  加载向量失败：{e}")
                return {}
        return {}
    
    def _save_vectors(self):
        """保存向量数据"""
        try:
            with open(self.vector_file, 'wb') as f:
                pickle.dump(self.vectors, f)
        except Exception as e:
            print(f"⚠️  保存向量失败：{e}")
    
    def _compute_text_vector(self, text: str) -> List[float]:
        """
        计算文本向量（简化版，使用字符级特征）
        实际应用中建议使用 sentence-transformers
        """
        # 简化实现：使用字符频率作为向量
        # 实际应该使用 sentence-transformers 或其他嵌入模型
        
        # 提取关键词
        keywords = self._extract_keywords(text)
        
        # 创建特征向量（100 维）
        vector = [0.0] * 100
        
        for i, keyword in enumerate(keywords[:100]):
            vector[i] = len(keyword) / 10.0
        
        # 归一化
        magnitude = sum(x**2 for x in vector) ** 0.5
        if magnitude > 0:
            vector = [x / magnitude for x in vector]
        
        return vector
    
    def _extract_keywords(self, text: str) -> List[str]:
        """提取关键词"""
        import re
        # 简单分词（实际应该使用 jieba 等分词工具）
        words = re.findall(r'[\u4e00-\u9fff]+', text)
        return words
    
    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """计算余弦相似度"""
        if len(vec1) != len(vec2):
            return 0.0
        
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        magnitude1 = sum(x**2 for x in vec1) ** 0.5
        magnitude2 = sum(x**2 for x in vec2) ** 0.5
        
        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0
        
        return dot_product / (magnitude1 * magnitude2)
    
    def get(self, query: str) -> Optional[Tuple[str, float]]:
        """
        从缓存中获取结果
        
        Args:
            query: 查询文本
            
        Returns:
            (缓存结果, 相似度) 或 None
        """
        self.stats["total_queries"] += 1
        
        # 计算查询向量
        query_vector = self._compute_text_vector(query)
        
        # 查找最相似的缓存项
        best_match = None
        best_similarity = 0.0
        
        for cache_key, cache_entry in self.cache_data.items():
            if cache_key not in self.vectors:
                # 如果向量不存在，重新计算
                self.vectors[cache_key] = self._compute_text_vector(cache_entry["query"])
            
            similarity = self._cosine_similarity(query_vector, self.vectors[cache_key])
            
            if similarity > best_similarity:
                best_similarity = similarity
                best_match = cache_entry
        
        # 检查是否达到阈值
        if best_similarity >= self.similarity_threshold:
            self.stats["hits"] += 1
            print(f"✅ 缓存命中！相似度：{best_similarity:.2%}")
            return (best_match["result"], best_similarity)
        else:
            self.stats["misses"] += 1
            if best_similarity > 0:
                print(f"❌ 缓存未命中（最高相似度：{best_similarity:.2%}，阈值：{self.similarity_threshold:.2%}）")
            return None
    
    def set(self, query: str, result: str):
        """
        设置缓存
        
        Args:
            query: 查询文本
            result: 结果
        """
        # 生成缓存键
        cache_key = hashlib.md5(query.encode('utf-8')).hexdigest()
        
        # 计算向量
        query_vector = self._compute_text_vector(query)
        
        # 保存缓存
        self.cache_data[cache_key] = {
            "query": query,
            "result": result,
            "timestamp": datetime.now().isoformat(),
        }
        
        self.vectors[cache_key] = query_vector
        
        # 持久化
        self._save_cache()
        self._save_vectors()
    
    def clear(self):
        """清空缓存"""
        self.cache_data = {}
        self.vectors = {}
        self._save_cache()
        self._save_vectors()
        print(f"✅ 缓存已清空：{self.cache_name}")
    
    def get_stats(self) -> Dict:
        """获取缓存统计信息"""
        hit_rate = 0.0
        if self.stats["total_queries"] > 0:
            hit_rate = self.stats["hits"] / self.stats["total_queries"]
        
        return {
            "cache_name": self.cache_name,
            "total_entries": len(self.cache_data),
            "total_queries": self.stats["total_queries"],
            "hits": self.stats["hits"],
            "misses": self.stats["misses"],
            "hit_rate": f"{hit_rate:.2%}",
            "similarity_threshold": f"{self.similarity_threshold:.2%}",
        }
    
    def print_stats(self):
        """打印统计信息"""
        stats = self.get_stats()
        print(f"\n📊 缓存统计 - {stats['cache_name']}")
        print(f"  缓存条目：{stats['total_entries']}")
        print(f"  总查询数：{stats['total_queries']}")
        print(f"  命中次数：{stats['hits']}")
        print(f"  未命中数：{stats['misses']}")
        print(f"  命中率：{stats['hit_rate']}")
        print(f"  相似度阈值：{stats['similarity_threshold']}\n")


class TwoLayerCacheManager:
    """两层缓存管理器"""
    
    def __init__(
        self,
        cache_dir: str = "./cache",
        similarity_threshold: float = 0.8
    ):
        """
        初始化两层缓存管理器
        
        Args:
            cache_dir: 缓存目录
            similarity_threshold: 相似度阈值（默认 0.8 = 80%）
        """
        print("🚀 初始化两层缓存系统...")
        
        self.cache_dir = cache_dir
        self.similarity_threshold = similarity_threshold
        
        # 第一层缓存：用户输入 → 优化后的提示词
        self.layer1_cache = VectorCache(
            cache_dir=cache_dir,
            cache_name="layer1_user_to_prompt",
            similarity_threshold=similarity_threshold
        )
        
        # 第二层缓存：优化后的提示词 → AI 输出结果
        self.layer2_cache = VectorCache(
            cache_dir=cache_dir,
            cache_name="layer2_prompt_to_result",
            similarity_threshold=similarity_threshold
        )
        
        print(f"✅ 两层缓存系统初始化完成")
        print(f"   - 缓存目录：{cache_dir}")
        print(f"   - 相似度阈值：{similarity_threshold:.2%}")
        print(f"   - 第一层缓存条目：{len(self.layer1_cache.cache_data)}")
        print(f"   - 第二层缓存条目：{len(self.layer2_cache.cache_data)}\n")
    
    def get_optimized_prompt(self, user_query: str) -> Optional[Tuple[str, float]]:
        """
        从第一层缓存获取优化后的提示词
        
        Args:
            user_query: 用户输入
            
        Returns:
            (优化后的提示词, 相似度) 或 None
        """
        print(f"🔍 第一层缓存查询：{user_query[:50]}...")
        return self.layer1_cache.get(user_query)
    
    def set_optimized_prompt(self, user_query: str, optimized_prompt: str):
        """
        设置第一层缓存
        
        Args:
            user_query: 用户输入
            optimized_prompt: 优化后的提示词
        """
        print(f"💾 第一层缓存保存")
        self.layer1_cache.set(user_query, optimized_prompt)
    
    def get_ai_result(self, optimized_prompt: str) -> Optional[Tuple[str, float]]:
        """
        从第二层缓存获取 AI 结果
        
        Args:
            optimized_prompt: 优化后的提示词
            
        Returns:
            (AI 结果, 相似度) 或 None
        """
        print(f"🔍 第二层缓存查询：{optimized_prompt[:50]}...")
        return self.layer2_cache.get(optimized_prompt)
    
    def set_ai_result(self, optimized_prompt: str, ai_result: str):
        """
        设置第二层缓存
        
        Args:
            optimized_prompt: 优化后的提示词
            ai_result: AI 结果
        """
        print(f"💾 第二层缓存保存")
        self.layer2_cache.set(optimized_prompt, ai_result)
    
    def clear_all(self):
        """清空所有缓存"""
        self.layer1_cache.clear()
        self.layer2_cache.clear()
        print("✅ 所有缓存已清空")
    
    def get_all_stats(self) -> Dict:
        """获取所有缓存统计信息"""
        return {
            "layer1": self.layer1_cache.get_stats(),
            "layer2": self.layer2_cache.get_stats(),
            "total_cache_size": self._get_cache_size(),
        }
    
    def print_all_stats(self):
        """打印所有统计信息"""
        print("\n" + "="*70)
        print("📊 两层缓存系统统计")
        print("="*70)
        
        self.layer1_cache.print_stats()
        self.layer2_cache.print_stats()
        
        # 计算总命中率
        total_queries = (
            self.layer1_cache.stats["total_queries"] +
            self.layer2_cache.stats["total_queries"]
        )
        total_hits = (
            self.layer1_cache.stats["hits"] +
            self.layer2_cache.stats["hits"]
        )
        
        if total_queries > 0:
            overall_hit_rate = total_hits / total_queries
            print(f"🎯 总体命中率：{overall_hit_rate:.2%}")
        
        print(f"💾 缓存大小：{self._get_cache_size()}")
        print("="*70 + "\n")
    
    def _get_cache_size(self) -> str:
        """获取缓存大小"""
        total_size = 0
        
        for filename in os.listdir(self.cache_dir):
            filepath = os.path.join(self.cache_dir, filename)
            if os.path.isfile(filepath):
                total_size += os.path.getsize(filepath)
        
        # 转换为可读格式
        if total_size < 1024:
            return f"{total_size} B"
        elif total_size < 1024 * 1024:
            return f"{total_size / 1024:.2f} KB"
        else:
            return f"{total_size / (1024 * 1024):.2f} MB"


class SentenceTransformerCache(VectorCache):
    """
    使用 Sentence Transformers 的向量缓存
    提供更准确的语义相似度计算
    """
    
    def __init__(self, cache_dir: str, cache_name: str, similarity_threshold: float = 0.8):
        """初始化"""
        # 尝试导入 sentence-transformers
        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
            self.use_transformer = True
            print(f"✅ 使用 Sentence Transformers 模型")
        except ImportError:
            self.use_transformer = False
            print(f"⚠️  sentence-transformers 未安装，使用简化版向量计算")
            print(f"   安装命令：pip install sentence-transformers")
        
        super().__init__(cache_dir, cache_name, similarity_threshold)
    
    def _compute_text_vector(self, text: str) -> List[float]:
        """计算文本向量"""
        if self.use_transformer:
            # 使用 Sentence Transformers
            embedding = self.model.encode(text, convert_to_numpy=True)
            return embedding.tolist()
        else:
            # 使用简化版
            return super()._compute_text_vector(text)


# 使用示例和测试
if __name__ == '__main__':
    print("=" * 70)
    print("🧪 两层缓存系统测试")
    print("=" * 70)
    print()
    
    # 初始化缓存管理器
    cache_manager = TwoLayerCacheManager(
        cache_dir="./cache",
        similarity_threshold=0.8
    )
    
    # 测试第一层缓存
    print("\n【测试 1】第一层缓存：用户输入 → 优化提示词")
    print("-" * 70)
    
    user_query_1 = "想去北京玩5天，带父母"
    optimized_prompt_1 = "详细的北京5天行程规划，适合老年人..."
    
    # 设置缓存
    cache_manager.set_optimized_prompt(user_query_1, optimized_prompt_1)
    print(f"✅ 已缓存：{user_query_1}\n")
    
    # 测试相似查询
    similar_query = "想去北京游玩5天，带着父母"
    result = cache_manager.get_optimized_prompt(similar_query)
    
    if result:
        prompt, similarity = result
        print(f"✅ 缓存命中！")
        print(f"   相似度：{similarity:.2%}")
        print(f"   返回：{prompt[:50]}...\n")
    else:
        print(f"❌ 缓存未命中\n")
    
    # 测试第二层缓存
    print("\n【测试 2】第二层缓存：优化提示词 → AI 结果")
    print("-" * 70)
    
    ai_result_1 = "北京5天行程：Day1 天安门，Day2 故宫..."
    
    # 设置缓存
    cache_manager.set_ai_result(optimized_prompt_1, ai_result_1)
    print(f"✅ 已缓存 AI 结果\n")
    
    # 测试相似提示词
    similar_prompt = "详细的北京5天行程规划，适合老人..."
    result = cache_manager.get_ai_result(similar_prompt)
    
    if result:
        ai_result, similarity = result
        print(f"✅ 缓存命中！")
        print(f"   相似度：{similarity:.2%}")
        print(f"   返回：{ai_result[:50]}...\n")
    else:
        print(f"❌ 缓存未命中\n")
    
    # 测试不相似的查询
    print("\n【测试 3】不相似查询（应该未命中）")
    print("-" * 70)
    
    different_query = "推荐上海美食攻略"
    result = cache_manager.get_optimized_prompt(different_query)
    
    if result:
        print(f"⚠️  意外命中")
    else:
        print(f"✅ 正确未命中（查询差异太大）\n")
    
    # 打印统计信息
    cache_manager.print_all_stats()
    
    # 测试清空缓存
    print("\n【测试 4】清空缓存")
    print("-" * 70)
    # cache_manager.clear_all()
    print("（已跳过清空，保留测试数据）\n")
    
    print("=" * 70)
    print("✅ 测试完成")
    print("=" * 70)
    print()
    print("💡 提示：")
    print("   - 第一层缓存可节省提示词优化时间")
    print("   - 第二层缓存可节省 AI 调用成本和时间")
    print("   - 相似度阈值 80% 可根据需要调整")
    print("   - 建议安装 sentence-transformers 获得更准确的语义匹配")
    print()
