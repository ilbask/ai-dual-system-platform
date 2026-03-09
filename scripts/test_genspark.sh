#!/bin/bash
# Genspark 集成测试脚本

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 脚本目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Genspark AI 集成测试${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# 切换到项目根目录
cd "$PROJECT_ROOT"

# 1. 检查 .env 文件
echo -e "${YELLOW}[1/5] 检查环境配置...${NC}"
if [ ! -f ".env" ]; then
    echo -e "${RED}❌ .env 文件不存在${NC}"
    echo "   请先创建 .env 文件："
    echo "   cp env_template.txt .env"
    exit 1
fi

# 检查是否启用 Genspark
USE_GENSPARK=$(grep "^USE_GENSPARK=" .env | cut -d '=' -f2 || echo "false")
if [ "$USE_GENSPARK" != "true" ]; then
    echo -e "${YELLOW}⚠️  USE_GENSPARK 未设置为 true${NC}"
    echo "   当前使用：阿里千问"
    echo ""
    echo "   如需测试 Genspark，请在 .env 中设置："
    echo "   USE_GENSPARK=true"
    echo ""
fi

# 检查 Genspark API Key
if [ "$USE_GENSPARK" = "true" ]; then
    GENSPARK_API_KEY=$(grep "^GENSPARK_API_KEY=" .env | cut -d '=' -f2 || echo "")
    if [ -z "$GENSPARK_API_KEY" ] || [ "$GENSPARK_API_KEY" = "your_genspark_api_key_here" ]; then
        echo -e "${RED}❌ GENSPARK_API_KEY 未配置${NC}"
        echo "   请在 .env 中设置有效的 API Key"
        exit 1
    fi
    echo -e "${GREEN}✅ Genspark 配置检查通过${NC}"
else
    echo -e "${GREEN}✅ 环境配置检查通过（阿里千问模式）${NC}"
fi
echo ""

# 2. 检查 Docker 服务（仅 Genspark）
if [ "$USE_GENSPARK" = "true" ]; then
    echo -e "${YELLOW}[2/5] 检查 Genspark2API 服务...${NC}"
    if command -v docker &> /dev/null; then
        if docker ps | grep -q genspark2api; then
            echo -e "${GREEN}✅ Genspark2API 服务正在运行${NC}"
        else
            echo -e "${RED}❌ Genspark2API 服务未运行${NC}"
            echo "   请先启动 Genspark2API 服务："
            echo "   docker-compose -f docker-compose.genspark.yml up -d"
            exit 1
        fi
    else
        echo -e "${YELLOW}⚠️  Docker 未安装，跳过服务检查${NC}"
    fi
else
    echo -e "${YELLOW}[2/5] 跳过 Genspark2API 服务检查（使用阿里千问）${NC}"
fi
echo ""

# 3. 检查 Python 依赖
echo -e "${YELLOW}[3/5] 检查 Python 依赖...${NC}"
if ! python3 -c "import langchain_openai" 2>/dev/null; then
    echo -e "${RED}❌ langchain-openai 未安装${NC}"
    echo "   请运行："
    echo "   pip3 install langchain-openai"
    exit 1
fi

if ! python3 -c "import langchain_community" 2>/dev/null; then
    echo -e "${RED}❌ langchain-community 未安装${NC}"
    echo "   请运行："
    echo "   pip3 install langchain-community"
    exit 1
fi
echo -e "${GREEN}✅ Python 依赖检查通过${NC}"
echo ""

# 4. 测试 API 连接
echo -e "${YELLOW}[4/5] 测试 API 连接...${NC}"
if [ "$USE_GENSPARK" = "true" ]; then
    # 测试 Genspark2API
    GENSPARK_BASE_URL=$(grep "^GENSPARK_BASE_URL=" .env | cut -d '=' -f2 || echo "http://localhost:7055/v1")
    BASE_URL_WITHOUT_V1="${GENSPARK_BASE_URL%/v1}"
    
    echo "   测试 URL: $BASE_URL_WITHOUT_V1"
    if curl -s -o /dev/null -w "%{http_code}" "$BASE_URL_WITHOUT_V1" | grep -q "200\|404"; then
        echo -e "${GREEN}✅ Genspark2API 连接成功${NC}"
    else
        echo -e "${RED}❌ 无法连接到 Genspark2API${NC}"
        echo "   请检查服务是否正常运行"
        exit 1
    fi
else
    echo -e "${YELLOW}⚠️  跳过 Genspark API 连接测试（使用阿里千问）${NC}"
fi
echo ""

# 5. 运行功能测试
echo -e "${YELLOW}[5/5] 运行功能测试...${NC}"
echo ""

if python3 genspark_integration.py; then
    echo ""
    echo -e "${GREEN}✅ 所有测试通过！${NC}"
else
    echo ""
    echo -e "${RED}❌ 测试失败${NC}"
    exit 1
fi

echo ""
echo -e "${BLUE}========================================${NC}"
echo -e "${GREEN}🎉 Genspark 集成测试完成${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""
echo "📝 下一步："
echo "   1. 启动 Web 服务："
echo "      ./scripts/deployment/start_travel_web.sh"
echo ""
echo "   2. 访问应用："
echo "      http://localhost:5001"
echo ""
echo "   3. 查看完整文档："
echo "      docs/GENSPARK_INTEGRATION.md"
echo ""
