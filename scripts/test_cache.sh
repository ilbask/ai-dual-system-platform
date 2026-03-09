#!/bin/bash
# 缓存系统测试脚本

echo "========================================================================"
echo "⚡ 两层缓存系统测试"
echo "========================================================================"
echo ""

# 切换到项目根目录
cd "$(dirname "$0")/.." || exit 1

# 颜色定义
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 测试步骤
echo "【步骤 1】检查缓存管理器模块"
echo "------------------------------------------------------------------------"
if [ -f "cache_manager.py" ]; then
    echo -e "${GREEN}✅ cache_manager.py 存在${NC}"
else
    echo -e "${RED}❌ cache_manager.py 不存在${NC}"
    exit 1
fi
echo ""

echo "【步骤 2】检查依赖"
echo "------------------------------------------------------------------------"
echo "检查 Python 版本..."
python3 --version

echo ""
echo "检查可选依赖（sentence-transformers）..."
if python3 -c "import sentence_transformers" 2>/dev/null; then
    echo -e "${GREEN}✅ sentence-transformers 已安装（推荐）${NC}"
    TRANSFORMERS_INSTALLED=true
else
    echo -e "${YELLOW}⚠️  sentence-transformers 未安装（使用简化版）${NC}"
    echo -e "${BLUE}   安装命令：pip3 install sentence-transformers${NC}"
    TRANSFORMERS_INSTALLED=false
fi
echo ""

echo "【步骤 3】运行缓存系统测试"
echo "------------------------------------------------------------------------"
python3 cache_manager.py

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ 缓存系统测试通过${NC}"
else
    echo -e "${RED}❌ 缓存系统测试失败${NC}"
    exit 1
fi
echo ""

echo "【步骤 4】检查缓存文件"
echo "------------------------------------------------------------------------"
if [ -d "cache" ]; then
    echo -e "${GREEN}✅ 缓存目录已创建${NC}"
    echo ""
    echo "缓存文件列表："
    ls -lh cache/
    echo ""
    echo "缓存大小："
    du -sh cache/
else
    echo -e "${RED}❌ 缓存目录不存在${NC}"
fi
echo ""

echo "【步骤 5】检查 .env 配置"
echo "------------------------------------------------------------------------"
if [ -f ".env" ]; then
    echo -e "${GREEN}✅ .env 文件存在${NC}"
    echo ""
    echo "缓存相关配置："
    grep -E "ENABLE_CACHE|CACHE_SIMILARITY" .env || echo -e "${YELLOW}⚠️  未找到缓存配置，将使用默认值${NC}"
else
    echo -e "${YELLOW}⚠️  .env 文件不存在，将使用默认配置${NC}"
fi
echo ""

echo "【步骤 6】测试 Web API（可选）"
echo "------------------------------------------------------------------------"
echo "检查服务是否运行..."
if lsof -i:5001 >/dev/null 2>&1; then
    echo -e "${GREEN}✅ Web 服务正在运行（端口 5001）${NC}"
    echo ""
    
    echo "测试缓存统计 API..."
    if command -v curl >/dev/null 2>&1; then
        echo "请求：GET http://localhost:5001/api/cache/stats"
        curl -s http://localhost:5001/api/cache/stats | python3 -m json.tool
        echo ""
    else
        echo -e "${YELLOW}⚠️  curl 未安装，跳过 API 测试${NC}"
    fi
else
    echo -e "${YELLOW}⚠️  Web 服务未运行，跳过 API 测试${NC}"
    echo -e "${BLUE}   启动命令：./scripts/deployment/start_travel_web.sh${NC}"
fi
echo ""

echo "========================================================================"
echo "📊 测试总结"
echo "========================================================================"
echo ""

if [ "$TRANSFORMERS_INSTALLED" = true ]; then
    echo -e "${GREEN}✅ 缓存系统已就绪（增强版）${NC}"
    echo "   - 使用 Sentence Transformers"
    echo "   - 语义匹配准确度：⭐⭐⭐⭐⭐"
else
    echo -e "${GREEN}✅ 缓存系统已就绪（基础版）${NC}"
    echo "   - 使用简化版向量计算"
    echo "   - 语义匹配准确度：⭐⭐⭐"
    echo ""
    echo -e "${BLUE}💡 提示：安装 sentence-transformers 可获得更准确的匹配${NC}"
    echo "   pip3 install sentence-transformers"
fi

echo ""
echo "📖 查看完整文档："
echo "   - docs/CACHE_SYSTEM.md"
echo "   - docs/CACHE_QUICK_REF.md"
echo "   - docs/CACHE_WORKFLOW.md"
echo ""

echo "🎯 下一步："
echo "   1. 访问 http://localhost:5001"
echo "   2. 输入查询，查看缓存工作情况"
echo "   3. 页面底部查看缓存统计"
echo "   4. 使用命令行工具：python3 scripts/manage_cache.py"
echo ""

echo "========================================================================"
