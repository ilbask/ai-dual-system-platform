# 📊 Genspark AI 完整安装流程图

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│         🚀 Genspark AI 集成完整安装流程                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘

                            开始
                             │
                             ▼
                    ┌────────────────┐
                    │  检查 Docker   │
                    │  是否已安装？  │
                    └────────┬───────┘
                             │
                    ┌────────┴────────┐
                    │                 │
                   是                否
                    │                 │
                    │                 ▼
                    │        ┌────────────────┐
                    │        │  安装 Docker   │
                    │        │   Desktop      │
                    │        └────────┬───────┘
                    │                 │
                    │        ┌────────┴────────┐
                    │        │                 │
                    │   方法 1: 官网下载    方法 2: Homebrew
                    │        │                 │
                    │        ▼                 ▼
                    │   下载 .dmg         brew install
                    │   拖入 Apps         --cask docker
                    │   启动 Docker       open Docker.app
                    │        │                 │
                    │        └────────┬────────┘
                    │                 │
                    │                 ▼
                    │        ┌────────────────┐
                    │        │  验证安装      │
                    │        │ docker --version│
                    │        └────────┬───────┘
                    │                 │
                    └─────────────────┘
                             │
                             ▼
                    ┌────────────────┐
                    │ 访问 Genspark  │
                    │  并登录账号    │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  打开开发者    │
                    │  工具 (F12)    │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │ Network 标签   │
                    │  发送问题      │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  复制 Cookie   │
                    │ session_id=xxx │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │ 运行部署脚本   │
                    │./QUICK_DEPLOY.sh│
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  输入 Cookie   │
                    │  设置 API Key  │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  Docker 拉取   │
                    │  镜像并启动    │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  验证服务      │
                    │ docker ps      │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  更新 .env     │
                    │ USE_GENSPARK   │
                    │ =true          │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  测试集成      │
                    │ python3 test   │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  重启 Web 服务 │
                    │ start_travel   │
                    └────────┬───────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  访问应用      │
                    │localhost:5001  │
                    └────────┬───────┘
                             │
                             ▼
                         ✅ 完成！
```

---

## 📝 详细步骤说明

### 当前进度：第 1 步 - 安装 Docker

```
进度：[▓░░░░░░░░░] 10%
当前步骤：安装 Docker Desktop
```

---

## 🎯 方法 1：官网下载（推荐）⭐

### 优点
- ✅ 最稳定可靠
- ✅ 官方支持
- ✅ 图形化安装
- ✅ 不需要命令行

### 步骤

#### 1. 确定您的 Mac 芯片类型

在终端运行：
```bash
uname -m
```

**结果判断**：
- `arm64` → Apple Silicon (M1/M2/M3)
- `x86_64` → Intel 芯片

#### 2. 下载 Docker Desktop

**Apple Silicon (M1/M2/M3) 用户**：
```
https://desktop.docker.com/mac/main/arm64/Docker.dmg
```

**Intel 芯片用户**：
```
https://desktop.docker.com/mac/main/amd64/Docker.dmg
```

或访问官网选择：
```
https://www.docker.com/products/docker-desktop/
```

#### 3. 安装步骤

1. 双击下载的 `Docker.dmg` 文件
2. 将 Docker 图标拖入 **Applications** 文件夹
3. 打开 **Applications** 文件夹
4. 双击 **Docker** 图标启动
5. 首次启动会请求权限，输入密码确认
6. 接受服务条款
7. 等待 Docker 启动完成（状态栏图标变绿）

#### 4. 验证安装

打开终端，运行：
```bash
docker --version
docker ps
```

看到版本信息即表示成功！

---

## 🍺 方法 2：使用 Homebrew

### 优点
- ✅ 命令行安装
- ✅ 便于管理和更新
- ✅ 适合开发者

### 前提条件

需要先安装 Homebrew。

#### 安装 Homebrew

打开终端，运行：
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**注意**：
- 需要输入管理员密码
- 安装过程需要 10-20 分钟
- 需要稳定的网络连接

#### 安装 Docker

Homebrew 安装完成后，运行：
```bash
brew install --cask docker
```

#### 启动 Docker Desktop

```bash
open /Applications/Docker.app
```

等待状态栏图标变绿。

#### 验证安装

```bash
docker --version
docker ps
```

---

## 🔍 验证芯片类型

运行以下命令确定您的 Mac 芯片：

```bash
uname -m
```

**输出解读**：

| 输出 | 芯片类型 | 下载版本 |
|------|---------|----------|
| `arm64` | Apple Silicon (M1/M2/M3) | Mac with Apple silicon |
| `x86_64` | Intel | Mac with Intel chip |

**或者**：

```bash
# 更详细的信息
system_profiler SPHardwareDataType | grep "Chip\|Processor"
```

---

## 📦 安装后配置

### 1. Docker Desktop 设置（可选）

打开 Docker Desktop → Settings：

- **Resources**：
  - CPUs: 2-4 核（推荐）
  - Memory: 4-8 GB（推荐）
  - Disk: 60 GB+

- **General**：
  - ✅ Start Docker Desktop when you log in（开机自启）

### 2. 测试 Docker

```bash
# 运行测试容器
docker run hello-world

# 如果看到 "Hello from Docker!"，说明一切正常
```

---

## 🚀 下一步：部署 Genspark2API

Docker 安装完成后，继续部署 Genspark2API：

### 快速部署（推荐）

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
./QUICK_DEPLOY.sh
```

### 手动部署

查看详细指南：
```bash
cat DEPLOY_GENSPARK_GUIDE.md
```

---

## 🐛 故障排查

### 问题 1：Docker 命令找不到

**错误**：`command not found: docker`

**解决**：
1. 确认 Docker Desktop 已启动（状态栏有图标）
2. 重启终端
3. 运行：`which docker`

### 问题 2：Docker Desktop 启动失败

**症状**：图标一直转圈或显示错误

**解决**：
1. 完全退出 Docker Desktop
2. 删除配置文件：
   ```bash
   rm -rf ~/Library/Group\ Containers/group.com.docker
   rm -rf ~/Library/Containers/com.docker.docker
   ```
3. 重新启动 Docker Desktop

### 问题 3：权限问题

**错误**：`permission denied`

**解决**：
```bash
# 重启 Docker Desktop
# 或重启 Mac
```

### 问题 4：网络问题

**症状**：下载速度慢或失败

**解决**：
1. 使用稳定的网络
2. 配置 Docker 镜像加速（中国大陆用户）：
   - Docker Desktop → Settings → Docker Engine
   - 添加镜像源配置

---

## 📚 学习资源

- [Docker 官方文档](https://docs.docker.com/)
- [Docker 入门教程](https://docs.docker.com/get-started/)
- [Docker Desktop 使用指南](https://docs.docker.com/desktop/)

---

## ⏱️ 预计时间

| 步骤 | 时间 |
|-----|------|
| 下载 Docker Desktop | 5-10 分钟 |
| 安装 Docker Desktop | 2-3 分钟 |
| 首次启动 | 2-5 分钟 |
| 验证测试 | 1 分钟 |
| **总计** | **10-20 分钟** |

---

## ✅ 完成检查清单

安装完成后，请确认：

- [ ] Docker Desktop 已安装
- [ ] Docker Desktop 正在运行（状态栏绿色图标）
- [ ] `docker --version` 命令有输出
- [ ] `docker ps` 命令可以运行
- [ ] `docker run hello-world` 测试成功

全部完成后，继续下一步：
```bash
./QUICK_DEPLOY.sh
```

---

**当前状态**：⏳ 等待安装 Docker

**下一步**：选择安装方法并完成 Docker 安装

**完成后**：运行 `./QUICK_DEPLOY.sh` 部署 Genspark2API

祝您安装顺利！🎉
