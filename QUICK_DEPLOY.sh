#!/bin/bash
# Genspark2API 快速部署命令（需要先安装 Docker）

echo "════════════════════════════════════════════════════════════"
echo "🚀 Genspark2API 快速部署"
echo "════════════════════════════════════════════════════════════"
echo ""

# 检查 Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker 未安装"
    echo ""
    echo "请先安装 Docker Desktop："
    echo "  macOS: https://docs.docker.com/desktop/install/mac-install/"
    echo ""
    echo "或使用 Homebrew 安装："
    echo "  brew install --cask docker"
    echo ""
    exit 1
fi

echo "✅ Docker 已安装"
echo ""

# 提示用户输入
echo "════════════════════════════════════════════════════════════"
echo "📝 请准备以下信息："
echo "════════════════════════════════════════════════════════════"
echo ""
echo "1️⃣  Genspark Cookie"
echo "   获取方式："
echo "   - 访问 https://www.genspark.ai 并登录"
echo "   - 按 F12 → Network → 发送问题"
echo "   - 复制 Cookie 中的 session_id=xxxxx"
echo ""
echo "2️⃣  API 密钥"
echo "   自定义一个密钥（建议 16 位以上）"
echo ""
echo "════════════════════════════════════════════════════════════"
echo ""

read -p "请输入 Genspark Cookie (session_id=xxxxx): " GS_COOKIE
read -p "请输入 API 密钥 (留空使用默认): " API_SECRET

if [ -z "$GS_COOKIE" ]; then
    echo "❌ Cookie 不能为空"
    exit 1
fi

if [ -z "$API_SECRET" ]; then
    API_SECRET="genspark_secret_2026"
    echo "使用默认密钥: $API_SECRET"
fi

echo ""
echo "════════════════════════════════════════════════════════════"
echo "🚀 开始部署..."
echo "════════════════════════════════════════════════════════════"
echo ""

# 创建数据目录
mkdir -p data/genspark

# 停止旧容器（如果存在）
if docker ps -a | grep -q genspark2api; then
    echo "停止旧容器..."
    docker stop genspark2api 2>/dev/null || true
    docker rm genspark2api 2>/dev/null || true
fi

# 拉取镜像
echo "拉取 Docker 镜像..."
docker pull deanxv/genspark2api:latest

# 启动容器
echo "启动 Genspark2API 服务..."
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

# 验证
if docker ps | grep -q genspark2api; then
    echo ""
    echo "════════════════════════════════════════════════════════════"
    echo "✅ 部署成功！"
    echo "════════════════════════════════════════════════════════════"
    echo ""
    echo "📊 服务信息："
    echo "  • 服务地址: http://localhost:7055"
    echo "  • API 密钥: $API_SECRET"
    echo ""
    echo "🔧 下一步："
    echo ""
    echo "1. 更新 .env 文件："
    echo "   USE_GENSPARK=true"
    echo "   GENSPARK_API_KEY=$API_SECRET"
    echo ""
    echo "2. 测试集成："
    echo "   python3 genspark_integration.py"
    echo ""
    echo "3. 重启服务："
    echo "   ./scripts/deployment/stop_travel_web.sh"
    echo "   ./scripts/deployment/start_travel_web_bg.sh"
    echo ""
    echo "📚 查看完整文档："
    echo "   cat DEPLOY_GENSPARK_GUIDE.md"
    echo ""
else
    echo ""
    echo "❌ 部署失败"
    echo ""
    echo "查看日志："
    echo "  docker logs genspark2api"
    echo ""
fi
