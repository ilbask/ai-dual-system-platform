# 🐳 Docker 安装指南 - 为您的 Mac 定制

## 📊 您的系统信息

```
芯片类型：Intel (x86_64)
系统版本：macOS 15.7.4
兼容性：✅ 完全支持 Docker Desktop
```

---

## 🚀 推荐安装方法：官网直接下载

### 第一步：下载 Docker Desktop

**您需要下载的版本**：Docker Desktop for Mac with **Intel chip**

#### 方法 A：直接下载链接（最快）

点击以下链接直接下载：
```
https://desktop.docker.com/mac/main/amd64/Docker.dmg
```

#### 方法 B：访问官网下载

1. 访问：https://www.docker.com/products/docker-desktop/
2. 点击 "Download for Mac"
3. 选择 "Mac with Intel chip"

**文件大小**：约 500-600 MB  
**下载时间**：5-10 分钟（取决于网速）

---

### 第二步：安装 Docker Desktop

1. **打开下载的文件**
   - 在 Downloads 文件夹找到 `Docker.dmg`
   - 双击打开

2. **拖入 Applications**
   - 将 Docker 图标拖入 Applications 文件夹
   - 等待复制完成

3. **启动 Docker**
   - 打开 Finder → Applications
   - 找到并双击 Docker 图标
   - 首次启动会弹出权限请求，点击 "OK"
   - 输入您的 Mac 密码确认

4. **接受条款**
   - 阅读并接受 Docker 服务条款

5. **等待启动**
   - 状态栏会出现 Docker 鲸鱼图标
   - 等待图标变为绿色（表示运行中）
   - 首次启动约需 2-5 分钟

---

### 第三步：验证安装

打开终端（Terminal），运行以下命令：

```bash
# 检查 Docker 版本
docker --version

# 检查 Docker 是否运行
docker ps

# 运行测试容器
docker run hello-world
```

**预期输出**：
```
Docker version 24.x.x, build xxxxx

CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES

Hello from Docker!
This message shows that your installation appears to be working correctly.
...
```

如果看到以上输出，说明 Docker 安装成功！✅

---

## 🎉 安装成功后的下一步

### 立即部署 Genspark2API

Docker 安装完成后，运行快速部署脚本：

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
./QUICK_DEPLOY.sh
```

脚本会引导您：
1. 输入 Genspark Cookie
2. 设置 API 密钥
3. 自动部署服务

---

## 📋 完整部署命令（复制粘贴版）

如果您已经有 Genspark Cookie，可以直接运行以下命令：

```bash
# 1. 创建数据目录
cd /Users/it/debao.huang/langchain_project/LLM_integrated
mkdir -p data/genspark

# 2. 拉取 Docker 镜像
docker pull deanxv/genspark2api:latest

# 3. 运行容器（请替换以下参数）
docker run -d \
  --name genspark2api \
  --restart always \
  -p 7055:7055 \
  -v "$(pwd)/data/genspark:/app/genspark2api/data" \
  -e "GS_COOKIE=session_id=你的cookie值" \
  -e "API_SECRET=your_secret_key_2026" \
  -e "TZ=Asia/Shanghai" \
  deanxv/genspark2api:latest

# 4. 验证部署
docker ps | grep genspark2api
curl http://localhost:7055

# 5. 更新 .env 配置
echo "USE_GENSPARK=true" >> .env
echo "GENSPARK_API_KEY=your_secret_key_2026" >> .env

# 6. 测试集成
python3 genspark_integration.py

# 7. 重启服务
./scripts/deployment/stop_travel_web.sh
./scripts/deployment/start_travel_web_bg.sh
```

---

## 🔧 Docker Desktop 推荐设置

安装后，打开 Docker Desktop → Settings（齿轮图标）：

### Resources（资源）

```
CPUs: 2-4 核
Memory: 4 GB
Swap: 1 GB
Disk image size: 60 GB
```

### General（常规）

- ✅ **Start Docker Desktop when you log in**（开机自启）
- ✅ **Use Docker Compose V2**

---

## 🐛 安装问题排查

### 问题 1：下载速度慢

**解决**：
- 使用稳定的网络
- 尝试使用手机热点
- 或从国内镜像下载

### 问题 2：安装时提示权限错误

**解决**：
- 确保您有管理员权限
- 右键 Docker.dmg → 打开
- 输入管理员密码

### 问题 3：Docker Desktop 无法启动

**解决**：
1. 检查系统版本（需要 macOS 11+）
2. 重启 Mac
3. 删除旧配置：
   ```bash
   rm -rf ~/Library/Group\ Containers/group.com.docker
   rm -rf ~/Library/Containers/com.docker.docker
   ```
4. 重新安装

### 问题 4：状态栏图标一直转圈

**解决**：
1. 等待 5-10 分钟（首次启动较慢）
2. 查看 Docker Desktop 窗口是否有错误信息
3. 重启 Docker Desktop
4. 重启 Mac

---

## 📞 获取帮助

### Docker 官方资源

- [Docker Desktop 安装文档](https://docs.docker.com/desktop/install/mac-install/)
- [Docker 故障排查](https://docs.docker.com/desktop/troubleshoot/overview/)
- [Docker 社区论坛](https://forums.docker.com/)

### 项目相关文档

- [完整部署指南](DEPLOY_GENSPARK_GUIDE.md)
- [快速参考](docs/GENSPARK_QUICK_REF.md)
- [5 分钟快速指南](docs/GENSPARK_5MIN_GUIDE.md)

---

## ⏱️ 时间规划

| 步骤 | 预计时间 |
|-----|---------|
| 下载 Docker Desktop | 5-10 分钟 |
| 安装 Docker Desktop | 2-3 分钟 |
| 首次启动 Docker | 2-5 分钟 |
| 获取 Genspark Cookie | 2 分钟 |
| 部署 Genspark2API | 3-5 分钟 |
| 配置和测试 | 3-5 分钟 |
| **总计** | **20-30 分钟** |

---

## 🎯 安装流程概览

```
1. 下载 Docker Desktop (Intel 版本)
   ↓
2. 安装到 Applications
   ↓
3. 启动 Docker Desktop
   ↓
4. 验证安装：docker --version
   ↓
5. 运行：./QUICK_DEPLOY.sh
   ↓
6. 完成！
```

---

## ✅ 准备开始？

### 立即下载 Docker Desktop

**您的下载链接**（Intel 芯片）：
```
https://desktop.docker.com/mac/main/amd64/Docker.dmg
```

### 或使用命令行

```bash
# 下载到 Downloads 文件夹
cd ~/Downloads
curl -L -o Docker.dmg "https://desktop.docker.com/mac/main/amd64/Docker.dmg"

# 打开安装
open Docker.dmg
```

---

**安装完成后，请告诉我，我会帮您继续部署 Genspark2API！** 🚀

---

**更新时间**：2026-01-28  
**系统**：macOS 15.7.4 (Intel)  
**状态**：⏳ 等待安装 Docker
