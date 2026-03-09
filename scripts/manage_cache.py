#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
缓存管理命令行工具
"""

import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cache_manager import TwoLayerCacheManager


def main():
    """主函数"""
    print("\n" + "="*70)
    print("⚡ 两层缓存系统管理工具")
    print("="*70 + "\n")
    
    # 初始化缓存管理器
    cache_manager = TwoLayerCacheManager(
        cache_dir="./cache",
        similarity_threshold=0.8
    )
    
    while True:
        print("\n请选择操作：")
        print("  1. 查看缓存统计")
        print("  2. 清空所有缓存")
        print("  3. 清空第一层缓存")
        print("  4. 清空第二层缓存")
        print("  5. 测试缓存匹配")
        print("  0. 退出")
        print()
        
        choice = input("请输入选项 (0-5): ").strip()
        
        if choice == '1':
            # 查看统计
            cache_manager.print_all_stats()
        
        elif choice == '2':
            # 清空所有缓存
            confirm = input("⚠️  确定要清空所有缓存吗？(yes/no): ").strip().lower()
            if confirm in ['yes', 'y']:
                cache_manager.clear_all()
            else:
                print("❌ 已取消")
        
        elif choice == '3':
            # 清空第一层缓存
            confirm = input("⚠️  确定要清空第一层缓存吗？(yes/no): ").strip().lower()
            if confirm in ['yes', 'y']:
                cache_manager.layer1_cache.clear()
            else:
                print("❌ 已取消")
        
        elif choice == '4':
            # 清空第二层缓存
            confirm = input("⚠️  确定要清空第二层缓存吗？(yes/no): ").strip().lower()
            if confirm in ['yes', 'y']:
                cache_manager.layer2_cache.clear()
            else:
                print("❌ 已取消")
        
        elif choice == '5':
            # 测试缓存匹配
            print("\n【测试缓存匹配】")
            print("-" * 70)
            
            query = input("请输入测试查询：").strip()
            if not query:
                print("❌ 查询不能为空")
                continue
            
            print("\n🔍 测试第一层缓存...")
            result = cache_manager.get_optimized_prompt(query)
            if result:
                prompt, similarity = result
                print(f"✅ 命中！相似度：{similarity:.2%}")
                print(f"   返回提示词：{prompt[:100]}...")
            else:
                print("❌ 未命中")
            
            print("\n🔍 测试第二层缓存...")
            if result:
                result2 = cache_manager.get_ai_result(prompt)
                if result2:
                    ai_result, similarity = result2
                    print(f"✅ 命中！相似度：{similarity:.2%}")
                    print(f"   返回结果：{ai_result[:100]}...")
                else:
                    print("❌ 未命中")
            else:
                print("⏭️  跳过（第一层未命中）")
        
        elif choice == '0':
            print("\n👋 再见！\n")
            break
        
        else:
            print("❌ 无效选项，请重新输入")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 再见！\n")
    except Exception as e:
        print(f"\n❌ 错误：{e}\n")
