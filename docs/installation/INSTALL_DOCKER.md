# 🐳 Docker 安装指南（macOS）

## 📋 概述

由于 Docker 安装需要管理员权限和交互式操作，请按照以下步骤手动完成安装。

---

## 🚀 方法 1：官方安装包（推荐，最简单）

### 步骤 1：下载 Docker Desktop

1. **访问 Docker 官网**
   ```
   https://www.docker.com/products/docker-desktop/
   ```

2. **选择对应版本**
   
   **如何确定您的 Mac 芯片类型？**
   
   打开终端，运行：
   ```bash
   uname -m
   ```
   
   - 如果显示 `arm64` → 下载 **"Mac with Apple silicon"**
   - 如果显示 `x86_64` → 下载 **"Mac with Intel chip"**

3. **下载文件**
   - 点击 "Download for Mac" 按钮
   - 选择对应芯片类型的版本
   - 等待下载完成（约 500MB）

### 步骤 2：安装 Docker Desktop

1. **打开下载的 `.dmg` 文件**
   - 双击 `Docker.dmg`

2. **拖入 Applications**
   - 将 Docker 图标拖入 Applications 文件夹

3. **启动 Docker Desktop**
   - 打开 Applications 文件夹
   - 双击 Docker 图标
   - 首次启动会请求管理员权限，输入密码确认

4. **等待启动完成**
   - 状态栏会出现 Docker 图标
   - 等待图标变为绿色（表示运行中）
   - 首次启动可能需要 2-5 分钟

### 步骤 3：验证安装

打开终端，运行：

```bash
docker --version
docker ps
```

如果看到版本信息和空的容器列表，说明安装成功！

---

## 🍺 方法 2：使用 Homebrew

### 步骤 1：安装 Homebrew

打开终端，运行：

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**注意**：
- 安装过程需要管理员密码
- 可能需要 10-20 分钟
- 按照提示完成安装

### 步骤 2：安装 Docker Desktop

```bash
brew install --cask docker
```

### 步骤 3：启动 Docker Desktop

```bash
open /Applications/Docker.app
```

等待 Docker 启动完成（状态栏图标变绿）

### 步骤 4：验证安装

```bash
docker --version
docker ps
```

---

## ✅ 安装完成后

### 下一步：部署 Genspark2API

Docker 安装完成后，运行快速部署脚本：

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
./QUICK_DEPLOY.sh
```

或按照详细指南手动部署：

```bash
cat DEPLOY_GENSPARK_GUIDE.md
```

---

## 🎯 完整部署流程

```
1. 安装 Docker Desktop（本文档）
   ↓
2. 获取 Genspark Cookie
   ↓
3. 运行 ./QUICK_DEPLOY.sh
   ↓
4. 更新 .env 配置
   ↓
5. 测试集成：python3 genspark_integration.py
   ↓
6. 重启服务
   ↓
7. 访问 http://localhost:5001
```

---

## 🐛 常见问题

### 问题 1：Docker Desktop 无法启动

**症状**：点击 Docker 图标后无响应

**解决**：
1. 检查系统版本（需要 macOS 11+）
2. 重启 Mac
3. 重新安装 Docker Desktop

### 问题 2：权限被拒绝

**错误**：`permission denied while trying to connect to the Docker daemon`

**解决**：
```bash
# 将当前用户添加到 docker 组
sudo usermod -aG docker $USER

# 重新登录或重启终端
```

### 问题 3：Docker 命令找不到

**错误**：`command not found: docker`

**解决**：
1. 确认 Docker Desktop 已启动（状态栏有图标）
2. 重启终端
3. 检查 PATH 环境变量

---

## 📊 系统要求

### macOS 版本要求

- **Docker Desktop 最新版**: macOS 11 (Big Sur) 或更高
- **推荐**: macOS 12 (Monterey) 或更高

### 硬件要求

- **RAM**: 至少 4GB（推荐 8GB+）
- **磁盘空间**: 至少 10GB 可用空间
- **CPU**: 支持虚拟化

### 检查系统版本

```bash
# 查看 macOS 版本
sw_vers

# 查看芯片类型
uname -m

# 查看可用磁盘空间
df -h
```

---

## 🔗 相关资源

- [Docker Desktop 官方下载](https://www.docker.com/products/docker-desktop/)
- [Docker 官方文档](https://docs.docker.com/desktop/install/mac-install/)
- [Homebrew 官网](https://brew.sh/)
- [Docker 入门教程](https://docs.docker.com/get-started/)

---

## 📞 获取帮助

安装遇到问题？

1. 查看 Docker 官方文档
2. 检查系统要求
3. 尝试重启 Mac
4. 使用官方安装包而非 Homebrew

---

## ⏱️ 预计时间

- **下载 Docker Desktop**: 5-10 分钟（取决于网速）
- **安装 Docker Desktop**: 2-3 分钟
- **首次启动**: 2-5 分钟
- **总计**: 约 15-20 分钟

---

**安装完成后，请运行**：
```bash
./QUICK_DEPLOY.sh
```

开始部署 Genspark2API 服务！🚀
