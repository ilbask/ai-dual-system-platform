# 快速开始指南

## 🚀 一分钟快速启动

### 1. 安装依赖
```bash
./install_dependencies.sh
```

### 2. 配置 API 密钥
```bash
# 复制配置模板
cp env_template.txt .env

# 编辑配置文件（填入你的 API 密钥）
nano .env  # 或使用其他编辑器
```

### 3. 运行程序
```bash
# 方式一：前台运行（推荐用于首次测试）
./start.sh

# 方式二：后台运行
./start_background.sh
```

---

## 📋 脚本说明

### `start.sh` - 前台启动脚本
**适用场景：** 交互式评分、调试、首次测试

**特点：**
- ✅ 前台运行，可以看到实时输出
- ✅ 自动检测并终止已有进程
- ✅ 日志同时显示在屏幕和保存到文件
- ✅ Ctrl+C 可直接停止

**使用方法：**
```bash
./start.sh
```

---

### `start_background.sh` - 后台启动脚本
**适用场景：** 长时间运行、无需交互

**特点：**
- ✅ 后台运行，不占用终端
- ✅ 自动检测并终止已有进程
- ✅ 日志保存到 `llm_agent.log`
- ✅ 进程 ID 保存到 `.llm_agent.pid`

**使用方法：**
```bash
# 启动
./start_background.sh

# 查看日志
tail -f llm_agent.log

# 停止
./stop.sh
```

---

### `stop.sh` - 停止脚本
**功能：** 停止正在运行的程序

**使用方法：**
```bash
./stop.sh
```

**特点：**
- ✅ 自动读取 PID 文件
- ✅ 先尝试优雅停止 (SIGTERM)
- ✅ 如失败则强制停止 (SIGKILL)
- ✅ 清理 PID 文件

---

### `status.sh` - 状态检查脚本
**功能：** 查看程序运行状态

**使用方法：**
```bash
./status.sh
```

**显示信息：**
- 进程 ID 和状态
- CPU 和内存使用率
- 运行时长
- 最近 10 行日志

---

## 💡 常见使用场景

### 场景1：首次测试
```bash
# 1. 安装依赖
./install_dependencies.sh

# 2. 配置 API 密钥
cp env_template.txt .env && nano .env

# 3. 前台运行测试
./start.sh
```

### 场景2：长期运行
```bash
# 1. 后台启动
./start_background.sh

# 2. 查看状态
./status.sh

# 3. 查看日志
tail -f llm_agent.log

# 4. 停止程序
./stop.sh
```

### 场景3：重启程序
```bash
# 方式一：使用启动脚本（会自动停止旧进程）
./start.sh

# 方式二：手动停止再启动
./stop.sh
./start_background.sh
```

### 场景4：调试问题
```bash
# 1. 查看状态
./status.sh

# 2. 查看完整日志
cat llm_agent.log

# 3. 查看最后 50 行日志
tail -n 50 llm_agent.log

# 4. 实时查看日志
tail -f llm_agent.log
```

---

## ⚠️ 注意事项

1. **首次运行**：请确保已配置至少一个模型的 API 密钥
2. **权限问题**：如果提示权限不足，运行 `chmod +x *.sh`
3. **端口占用**：如果程序无法启动，检查是否有旧进程占用资源
4. **日志文件**：日志文件会持续增长，建议定期清理

---

## 🆘 故障排查

### 问题1：无法启动
```bash
# 检查是否有残留进程
ps aux | grep large_model_comparison_agent.py

# 手动杀死进程
pkill -9 -f large_model_comparison_agent.py

# 重新启动
./start.sh
```

### 问题2：脚本没有执行权限
```bash
chmod +x *.sh
```

### 问题3：API 调用失败
```bash
# 检查 .env 配置
cat .env

# 查看错误日志
tail -n 100 llm_agent.log
```

---

## 📚 更多信息

详细文档请查看 [README.md](README.md)



