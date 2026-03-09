#!/bin/bash
# Genspark2API 快速部署脚本

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo ""
echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║                                                            ║${NC}"
echo -e "${BLUE}║          🌟 Genspark2API 快速部署向导 🌟                  ║${NC}"
echo -e "${BLUE}║                                                            ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# 检查 Docker
echo -e "${YELLOW}[步骤 1/4] 检查 Docker 环境...${NC}"
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker 未安装${NC}"
    echo ""
    echo "请先安装 Docker："
    echo "  macOS: https://docs.docker.com/desktop/install/mac-install/"
    echo "  Linux: https://docs.docker.com/engine/install/"
    echo ""
    exit 1
fi
echo -e "${GREEN}✅ Docker 已安装${NC}"
echo ""

# 获取 Cookie
echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
echo -e "${YELLOW}[步骤 2/4] 获取 Genspark Cookie${NC}"
echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
echo ""
echo "📝 请按照以下步骤获取 Genspark Cookie："
echo ""
echo "  1️⃣  打开浏览器访问：${CYAN}https://www.genspark.ai${NC}"
echo "  2️⃣  完成登录"
echo "  3️⃣  按 ${CYAN}F12${NC}（Windows/Linux）或 ${CYAN}Command+Option+I${NC}（Mac）打开开发者工具"
echo "  4️⃣  切换到 ${CYAN}Network（网络）${NC} 标签"
echo "  5️⃣  在 Genspark 页面输入任意问题"
echo "  6️⃣  点击任意请求，查看 ${CYAN}Request Headers${NC}"
echo "  7️⃣  找到 ${CYAN}Cookie${NC} 字段，复制 ${CYAN}session_id=xxxxx${NC} 部分"
echo ""
echo -e "${YELLOW}示例：${NC}session_id=f9c60xxxxxxcb6d"
echo ""
read -p "请输入您的 Genspark Cookie（session_id=xxxxx）: " GS_COOKIE
echo ""

if [ -z "$GS_COOKIE" ]; then
    echo -e "${RED}❌ Cookie 不能为空${NC}"
    exit 1
fi

# 验证 Cookie 格式
if [[ ! "$GS_COOKIE" =~ ^session_id= ]]; then
    echo -e "${YELLOW}⚠️  Cookie 格式可能不正确（应以 session_id= 开头）${NC}"
    read -p "是否继续？(y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo -e "${GREEN}✅ Cookie 已获取${NC}"
echo ""

# 设置 API 密钥
echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
echo -e "${YELLOW}[步骤 3/4] 设置 API 密钥${NC}"
echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
echo ""
echo "请设置一个自定义的 API 密钥（用于 LangChain 调用）"
echo -e "${YELLOW}建议：${NC}使用字母、数字组合，至少 16 位"
echo ""
read -p "请输入 API 密钥（留空使用默认值 'genspark_secret_2026'）: " API_SECRET
echo ""

if [ -z "$API_SECRET" ]; then
    API_SECRET="genspark_secret_2026"
    echo -e "${CYAN}使用默认密钥：${API_SECRET}${NC}"
fi

echo -e "${GREEN}✅ API 密钥已设置${NC}"
echo ""

# 部署服务
echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
echo -e "${YELLOW}[步骤 4/4] 部署 Genspark2API 服务${NC}"
echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
echo ""

# 检查是否已有容器
if docker ps -a | grep -q genspark2api; then
    echo -e "${YELLOW}⚠️  检测到已存在的 genspark2api 容器${NC}"
    read -p "是否删除并重新创建？(y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "正在停止并删除旧容器..."
        docker stop genspark2api 2>/dev/null || true
        docker rm genspark2api 2>/dev/null || true
        echo -e "${GREEN}✅ 旧容器已删除${NC}"
    else
        echo "保留现有容器，退出部署"
        exit 0
    fi
fi

echo "正在拉取 Docker 镜像..."
docker pull deanxv/genspark2api:latest

echo ""
echo "正在启动 Genspark2API 服务..."
docker run -d \
  --name genspark2api \
  --restart always \
  -p 7055:7055 \
  -v "$(pwd)/data/genspark:/app/genspark2api/data" \
  -e "GS_COOKIE=$GS_COOKIE" \
  -e "API_SECRET=$API_SECRET" \
  -e "TZ=Asia/Shanghai" \
  -e "AUTO_DEL_CHAT=0" \
  -e "REASONING_HIDE=0" \
  -e "REQUEST_RATE_LIMIT=60" \
  deanxv/genspark2api:latest

echo ""
echo "等待服务启动..."
sleep 5

# 验证服务
echo ""
echo -e "${YELLOW}验证服务状态...${NC}"
if docker ps | grep -q genspark2api; then
    echo -e "${GREEN}✅ Genspark2API 服务已成功启动！${NC}"
else
    echo -e "${RED}❌ 服务启动失败${NC}"
    echo ""
    echo "查看日志："
    docker logs genspark2api
    exit 1
fi

# 更新项目 .env 文件
echo ""
echo -e "${YELLOW}更新项目配置...${NC}"
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="$PROJECT_ROOT/.env"

if [ -f "$ENV_FILE" ]; then
    # 检查是否已有 GENSPARK_API_KEY
    if grep -q "^GENSPARK_API_KEY=" "$ENV_FILE"; then
        # 更新现有配置
        sed -i.bak "s|^GENSPARK_API_KEY=.*|GENSPARK_API_KEY=$API_SECRET|" "$ENV_FILE"
        echo -e "${GREEN}✅ 已更新 .env 文件中的 GENSPARK_API_KEY${NC}"
    else
        echo -e "${YELLOW}⚠️  .env 文件中未找到 GENSPARK_API_KEY，请手动添加${NC}"
    fi
else
    echo -e "${YELLOW}⚠️  未找到 .env 文件${NC}"
fi

# 完成
echo ""
echo -e "${GREEN}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║                                                            ║${NC}"
echo -e "${GREEN}║              🎉 部署完成！🎉                              ║${NC}"
echo -e "${GREEN}║                                                            ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${CYAN}📊 服务信息：${NC}"
echo "  • 服务地址：http://localhost:7055"
echo "  • API 地址：http://localhost:7055/v1"
echo "  • API 密钥：$API_SECRET"
echo ""
echo -e "${CYAN}🔧 管理命令：${NC}"
echo "  • 查看日志：docker logs genspark2api"
echo "  • 查看状态：docker ps | grep genspark2api"
echo "  • 停止服务：docker stop genspark2api"
echo "  • 启动服务：docker start genspark2api"
echo "  • 重启服务：docker restart genspark2api"
echo ""
echo -e "${CYAN}📝 下一步：${NC}"
echo "  1. 确认 .env 文件中的配置："
echo "     ${YELLOW}USE_GENSPARK=true${NC}"
echo "     ${YELLOW}GENSPARK_API_KEY=$API_SECRET${NC}"
echo ""
echo "  2. 运行测试："
echo "     ${YELLOW}python3 genspark_integration.py${NC}"
echo ""
echo "  3. 启动旅游推荐服务："
echo "     ${YELLOW}./scripts/deployment/start_travel_web.sh${NC}"
echo ""
echo -e "${CYAN}📚 查看文档：${NC}"
echo "  • 完整指南：docs/GENSPARK_INTEGRATION.md"
echo "  • 快速参考：docs/GENSPARK_QUICK_REF.md"
echo ""
