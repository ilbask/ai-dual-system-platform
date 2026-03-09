#!/bin/bash
# Docker 安装检查和验证脚本

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

echo ""
echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}           🐳 Docker 安装检查和验证工具${NC}"
echo -e "${BLUE}════════════════════════════════════════════════════════════${NC}"
echo ""

# 检查 1: Docker 命令是否存在
echo -e "${YELLOW}[检查 1/5] Docker 命令是否可用...${NC}"
if command -v docker &> /dev/null; then
    DOCKER_VERSION=$(docker --version)
    echo -e "${GREEN}✅ Docker 已安装: $DOCKER_VERSION${NC}"
else
    echo -e "${RED}❌ Docker 未安装${NC}"
    echo ""
    echo -e "${CYAN}请按照以下步骤安装 Docker：${NC}"
    echo ""
    echo "方法 1：官网下载（推荐）"
    echo "  1. 访问：https://www.docker.com/products/docker-desktop/"
    echo "  2. 下载 Intel 版本：https://desktop.docker.com/mac/main/amd64/Docker.dmg"
    echo "  3. 双击 Docker.dmg，拖入 Applications"
    echo "  4. 打开 Docker Desktop，等待启动"
    echo ""
    echo "方法 2：使用 Homebrew"
    echo "  1. 打开终端，运行："
    echo "     /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
    echo "  2. 安装 Docker："
    echo "     brew install --cask docker"
    echo "  3. 启动 Docker："
    echo "     open /Applications/Docker.app"
    echo ""
    echo "安装完成后，重新运行此脚本验证。"
    echo ""
    exit 1
fi
echo ""

# 检查 2: Docker daemon 是否运行
echo -e "${YELLOW}[检查 2/5] Docker 服务是否运行...${NC}"
if docker info &> /dev/null; then
    echo -e "${GREEN}✅ Docker 服务正在运行${NC}"
else
    echo -e "${RED}❌ Docker 服务未运行${NC}"
    echo ""
    echo -e "${CYAN}请启动 Docker Desktop：${NC}"
    echo "  1. 打开 Applications 文件夹"
    echo "  2. 双击 Docker 图标"
    echo "  3. 等待状态栏图标变绿"
    echo ""
    echo "或使用命令行启动："
    echo "  open /Applications/Docker.app"
    echo ""
    exit 1
fi
echo ""

# 检查 3: 运行测试容器
echo -e "${YELLOW}[检查 3/5] 运行测试容器...${NC}"
if docker run --rm hello-world &> /dev/null; then
    echo -e "${GREEN}✅ Docker 容器运行正常${NC}"
else
    echo -e "${RED}❌ Docker 容器运行失败${NC}"
    echo ""
    echo "请检查 Docker Desktop 设置"
    exit 1
fi
echo ""

# 检查 4: Docker Compose
echo -e "${YELLOW}[检查 4/5] Docker Compose 是否可用...${NC}"
if docker compose version &> /dev/null; then
    COMPOSE_VERSION=$(docker compose version)
    echo -e "${GREEN}✅ Docker Compose 已安装: $COMPOSE_VERSION${NC}"
else
    echo -e "${YELLOW}⚠️  Docker Compose 不可用（可选）${NC}"
fi
echo ""

# 检查 5: 系统资源
echo -e "${YELLOW}[检查 5/5] 系统资源检查...${NC}"
DOCKER_INFO=$(docker info 2>/dev/null)
if echo "$DOCKER_INFO" | grep -q "CPUs"; then
    CPUS=$(echo "$DOCKER_INFO" | grep "CPUs:" | awk '{print $2}')
    MEMORY=$(echo "$DOCKER_INFO" | grep "Total Memory:" | awk '{print $3, $4}')
    echo -e "${GREEN}✅ Docker 资源配置:${NC}"
    echo "   CPUs: $CPUS"
    echo "   Memory: $MEMORY"
else
    echo -e "${YELLOW}⚠️  无法获取资源信息${NC}"
fi
echo ""

# 检查 6: 网络连接
echo -e "${YELLOW}[额外检查] Docker Hub 连接...${NC}"
if docker pull alpine:latest &> /dev/null; then
    echo -e "${GREEN}✅ Docker Hub 连接正常${NC}"
    docker rmi alpine:latest &> /dev/null
else
    echo -e "${YELLOW}⚠️  Docker Hub 连接较慢或失败（不影响本地使用）${NC}"
fi
echo ""

# 总结
echo -e "${GREEN}════════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}           ✅ Docker 安装验证通过！${NC}"
echo -e "${GREEN}════════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "${CYAN}📊 Docker 信息：${NC}"
docker --version
docker info | grep -E "Server Version|Operating System|OSType|Architecture|CPUs|Total Memory" | sed 's/^/  /'
echo ""
echo -e "${CYAN}🎯 下一步：部署 Genspark2API${NC}"
echo ""
echo "运行以下命令开始部署："
echo -e "  ${YELLOW}cd /Users/it/debao.huang/langchain_project/LLM_integrated${NC}"
echo -e "  ${YELLOW}./QUICK_DEPLOY.sh${NC}"
echo ""
echo "或查看详细指南："
echo -e "  ${YELLOW}cat DEPLOY_GENSPARK_GUIDE.md${NC}"
echo ""
