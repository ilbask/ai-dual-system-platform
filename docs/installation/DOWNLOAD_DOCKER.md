# 🐳 Docker Desktop 下载指南

## 📥 您的系统：Intel Mac (x86_64)

---

## 🚀 方法 1：浏览器直接下载（推荐）⭐

### 下载链接

**Intel Mac 专用下载链接**：
```
https://desktop.docker.com/mac/main/amd64/Docker.dmg
```

### 操作步骤

1. **复制上面的链接**
2. **在浏览器中打开**（Chrome、Safari、Firefox 等）
3. **等待下载完成**
   - 文件名：`Docker.dmg`
   - 大小：约 500-600 MB
   - 位置：`~/Downloads/` 文件夹
   - 时间：5-10 分钟（取决于网速）

4. **下载完成后**
   - 在 Downloads 文件夹找到 `Docker.dmg`
   - 双击打开
   - 将 Docker 拖入 Applications

---

## 🌐 方法 2：官网下载页面

如果直接链接无法下载，访问官网：

```
https://www.docker.com/products/docker-desktop/
```

### 步骤

1. 点击 **"Download for Mac"** 按钮
2. 选择 **"Mac with Intel chip"**
3. 等待下载完成
4. 双击 `Docker.dmg` 安装

---

## 🍎 方法 3：使用 App Store（如果可用）

某些版本的 Docker 可能在 App Store 提供：

1. 打开 **App Store**
2. 搜索 **"Docker"**
3. 如果找到，点击 **"获取"** 下载

---

## 📦 下载后的安装步骤

### 1. 打开 Docker.dmg

```bash
# 如果在 Downloads 文件夹
open ~/Downloads/Docker.dmg
```

或在 Finder 中双击 `Docker.dmg`

### 2. 拖入 Applications

- 将 Docker 图标拖入 Applications 文件夹
- 等待复制完成（约 1-2 分钟）

### 3. 启动 Docker Desktop

```bash
open /Applications/Docker.app
```

或：
- 打开 Finder → Applications
- 双击 Docker 图标

### 4. 授权

- 首次启动会请求权限
- 输入您的 Mac 密码
- 点击 "OK" 确认

### 5. 等待启动

- 状态栏会出现 Docker 鲸鱼图标
- 等待图标变为绿色（表示运行中）
- 首次启动约需 2-5 分钟

### 6. 验证安装

打开终端，运行：
```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
./scripts/check_docker.sh
```

---

## 🔍 验证 Docker 是否安装成功

### 快速检查

```bash
# 检查版本
docker --version

# 检查服务
docker ps

# 运行测试
docker run hello-world
```

### 完整检查

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
./scripts/check_docker.sh
```

如果所有检查都通过，说明安装成功！✅

---

## 🐛 下载问题排查

### 问题 1：下载速度慢

**解决方案**：
- 使用稳定的网络连接
- 尝试使用手机热点
- 换个时间段重试
- 使用下载工具（如迅雷）

### 问题 2：下载失败

**解决方案**：
- 检查网络连接
- 尝试使用 VPN
- 从国内镜像下载（如阿里云镜像）

### 问题 3：文件损坏

**症状**：双击 Docker.dmg 提示文件损坏

**解决方案**：
- 删除下载的文件
- 重新下载
- 检查磁盘空间

---

## 📊 下载信息

| 项目 | 信息 |
|-----|------|
| **文件名** | Docker.dmg |
| **大小** | 约 500-600 MB |
| **版本** | Intel Mac (x86_64) |
| **下载链接** | https://desktop.docker.com/mac/main/amd64/Docker.dmg |
| **保存位置** | ~/Downloads/ |
| **预计时间** | 5-10 分钟 |

---

## 🎯 下载完成后的操作

### 1. 安装 Docker Desktop

```bash
# 打开下载的文件
open ~/Downloads/Docker.dmg

# 拖入 Applications 后启动
open /Applications/Docker.app
```

### 2. 验证安装

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
./scripts/check_docker.sh
```

### 3. 部署 Genspark2API

```bash
./QUICK_DEPLOY.sh
```

---

## 🔗 相关资源

- [Docker Desktop 官网](https://www.docker.com/products/docker-desktop/)
- [Docker 安装文档](https://docs.docker.com/desktop/install/mac-install/)
- [Docker 入门教程](https://docs.docker.com/get-started/)

---

## 📞 需要帮助？

### 查看详细指南

```bash
# 查看完整安装指南
cat INSTALL_DOCKER_FOR_YOUR_MAC.md

# 查看安装流程图
cat INSTALLATION_FLOWCHART.md
```

### 常见问题

查看文档：
```bash
cat INSTALL_DOCKER.md
```

---

## ✅ 安装检查清单

- [ ] 下载 Docker.dmg（约 500MB）
- [ ] 双击打开 Docker.dmg
- [ ] 拖入 Applications 文件夹
- [ ] 启动 Docker Desktop
- [ ] 输入密码授权
- [ ] 等待状态栏图标变绿
- [ ] 运行 `./scripts/check_docker.sh` 验证
- [ ] 所有检查通过 ✅

---

## 🎉 下一步

Docker 安装并验证成功后：

```bash
# 部署 Genspark2API
./QUICK_DEPLOY.sh

# 或查看详细指南
cat DEPLOY_GENSPARK_GUIDE.md
```

---

**当前状态**：⏳ 等待下载和安装 Docker

**下载链接**：https://desktop.docker.com/mac/main/amd64/Docker.dmg

**安装完成后运行**：`./scripts/check_docker.sh`

祝您安装顺利！🚀
