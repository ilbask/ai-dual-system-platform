# 🔧 安装文档

## 📚 文档列表

### 1. Docker 安装指南
📖 **[INSTALL_DOCKER.md](INSTALL_DOCKER.md)**
- macOS Docker 安装方法
- 官方下载和 Homebrew 方式
- 安装步骤说明

### 2. Docker 下载指南
📖 **[DOWNLOAD_DOCKER.md](DOWNLOAD_DOCKER.md)**
- Docker Desktop 下载链接
- 网络问题解决方案
- 手动安装步骤

### 3. Mac 专用安装指南
📖 **[INSTALL_DOCKER_FOR_YOUR_MAC.md](INSTALL_DOCKER_FOR_YOUR_MAC.md)**
- 针对 Intel Mac 的安装指南
- 直接下载链接
- 定制化安装步骤

### 4. 安装流程图
📖 **[INSTALLATION_FLOWCHART.md](INSTALLATION_FLOWCHART.md)**
- 完整安装流程图
- Docker 检查到应用访问
- 可视化步骤

---

## 🚀 快速安装

### macOS 安装 Docker

#### 方法 1：官方下载（推荐）

```bash
# 1. 下载 Docker Desktop
# Intel Mac: https://desktop.docker.com/mac/main/amd64/Docker.dmg
# Apple Silicon: https://desktop.docker.com/mac/main/arm64/Docker.dmg

# 2. 安装
双击 Docker.dmg → 拖动到 Applications

# 3. 启动
打开 Applications → Docker

# 4. 验证
docker --version
docker ps
```

#### 方法 2：Homebrew

```bash
# 安装 Homebrew（如果未安装）
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 安装 Docker
brew install --cask docker

# 启动 Docker Desktop
open /Applications/Docker.app

# 验证
docker --version
```

---

## 🧪 验证安装

### 运行检查脚本

```bash
./scripts/check_docker.sh
```

### 手动验证

```bash
# 检查 Docker 版本
docker --version

# 检查 Docker 服务
docker ps

# 运行测试容器
docker run hello-world
```

---

## 🆘 故障排查

### Docker 未启动

```bash
# 启动 Docker Desktop
open /Applications/Docker.app

# 等待 30 秒后验证
docker ps
```

### 权限问题

```bash
# 将用户添加到 docker 组
sudo dkutil group add docker $USER

# 重新登录或重启
```

### 网络问题

- 使用官方下载链接（见 DOWNLOAD_DOCKER.md）
- 或使用国内镜像源

---

## 📖 相关文档

- [项目主文档](../../README.md)
- [Genspark 部署](../genspark/DEPLOY_GENSPARK_GUIDE.md)
- [服务状态](../../SERVICE_STATUS.md)

---

**更新时间：** 2026-01-28  
**文档数量：** 4 个
