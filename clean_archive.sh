#!/bin/bash

# 清理归档文件脚本
# 功能：删除 archive/ 目录中的旧文件，节省空间

PROJECT_DIR="/Users/it/debao.huang/langchain_project/LLM_integrated"
cd "$PROJECT_DIR" || exit 1

echo "🗑️  归档文件清理工具"
echo "═══════════════════════════════════════════════════════"
echo ""

# 检查 archive 目录是否存在
if [ ! -d "archive" ]; then
    echo "✅ archive/ 目录不存在，无需清理"
    exit 0
fi

# 统计归档文件信息
echo "📊 归档目录分析："
echo ""
echo "目录大小："
du -sh archive/
echo ""
echo "文件列表："
find archive/ -type f | sort
echo ""
echo "文件统计："
echo "  - 总文件数：$(find archive/ -type f | wc -l | tr -d ' ')"
echo "  - LLM 对比工具：$(find archive/old_llm_comparison/ -type f 2>/dev/null | wc -l | tr -d ' ') 个文件"
echo "  - 测试文件：$(find archive/test_files/ -type f 2>/dev/null | wc -l | tr -d ' ') 个文件"
echo "  - 旧文档：$(find archive/docs/ -type f 2>/dev/null | wc -l | tr -d ' ') 个文件"
echo ""

# 询问用户是否确认删除
echo "⚠️  警告：此操作将永久删除以下内容："
echo "  1. archive/old_llm_comparison/ - 旧的 LLM 多模型对比工具"
echo "  2. archive/test_files/ - 测试脚本和临时工具"
echo "  3. archive/docs/ - 旧版本文档"
echo ""
echo "💾 建议：如需保留，请先备份 archive/ 目录"
echo ""

read -p "❓ 确认删除归档文件？(yes/no): " confirm

if [ "$confirm" != "yes" ]; then
    echo ""
    echo "❌ 取消删除操作"
    echo ""
    echo "💡 提示："
    echo "   - 如需手动删除特定内容："
    echo "     rm -rf archive/old_llm_comparison/  # 删除旧 LLM 工具"
    echo "     rm -rf archive/test_files/          # 删除测试文件"
    echo "     rm -rf archive/docs/                # 删除旧文档"
    echo ""
    exit 0
fi

echo ""
echo "🗑️  开始删除归档文件..."

# 删除归档目录
rm -rf archive/

if [ $? -eq 0 ]; then
    echo "✅ 归档文件已删除"
    echo ""
    echo "📊 清理效果："
    echo "  - 删除目录：archive/"
    echo "  - 节省空间：约 392KB"
    echo ""
    echo "✨ 清理完成！项目更加简洁！"
else
    echo "❌ 删除失败，请检查权限"
    exit 1
fi

echo ""
echo "📁 当前目录结构："
echo ""
ls -lh | grep "^d" | awk '{print "  📁 " $9}'
echo ""
echo "🚀 项目已优化，可以继续使用："
echo "   cd scripts/deployment"
echo "   ./start_travel_web.sh"
echo ""
