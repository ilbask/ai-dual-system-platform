# 🌏 智能旅游建议系统 - 快速启动指南

## 📋 系统功能

智能旅游建议系统基于**阿里千问大模型**，结合多个旅游网站数据，为用户提供全面的旅行建议。

### 主要特性

- 🤖 **AI 驱动**: 使用阿里千问 (Qwen) 大模型生成个性化建议
- 🌐 **多源整合**: 整合小红书、马蜂窝等旅游网站信息
- 💻 **Web 界面**: 简洁易用的网页交互界面
- ⚡ **实时响应**: 快速生成详细的旅行方案

## 🚀 快速启动

### 方式 1: 前台运行（推荐开发调试）

```bash
./start_travel_web.sh
```

- ✅ 控制台实时显示日志
- ✅ 按 `Ctrl+C` 即可停止
- ✅ 适合开发调试

### 方式 2: 后台运行（推荐生产环境）

```bash
# 启动服务
./start_travel_web_bg.sh

# 查看日志
tail -f travel_web.log

# 停止服务
./stop_travel_web.sh
```

- ✅ 后台守护运行
- ✅ 自动记录日志
- ✅ 适合长期运行

## 📝 使用步骤

### 1️⃣ 配置 API 密钥

确保 `.env` 文件中已配置阿里千问 API 密钥：

```bash
# 如果没有 .env 文件，从模板创建
cp env_template.txt .env

# 编辑 .env 文件，填入你的密钥
nano .env
```

`.env` 文件内容：
```
DASHSCOPE_API_KEY=sk-your-dashscope-api-key
```

获取密钥地址：
- 阿里千问: https://dashscope.console.aliyun.com/apiKey

### 2️⃣ 安装依赖

```bash
# 安装基础依赖
./install_dependencies.sh

# 安装 Web 依赖
./install_web_dependencies.sh
```

### 3️⃣ 启动服务

```bash
./start_travel_web.sh
```

启动成功后，你会看到：
```
===================================
📍 Web 服务将在以下地址启动：
   http://localhost:5000

🛑 按 Ctrl+C 停止服务
===================================
```

### 4️⃣ 访问界面

在浏览器中打开：
```
http://localhost:5000
```

### 5️⃣ 使用系统

1. **输入目的地**: 例如 "成都"、"日本东京"
2. **填写偏好** (可选): 例如 "美食、文化体验、购物"
3. **点击按钮**: "获取旅行建议"
4. **等待生成**: 系统会综合 AI 和旅游网站数据给出建议

## 📂 脚本说明

| 脚本名称 | 功能 | 使用场景 |
|---------|------|---------|
| `start_travel_web.sh` | 前台启动 Web 服务 | 开发调试 |
| `start_travel_web_bg.sh` | 后台启动 Web 服务 | 生产运行 |
| `stop_travel_web.sh` | 停止 Web 服务 | 停止服务 |

## 🔧 常见问题

### Q1: 启动失败怎么办？

**检查依赖：**
```bash
python3 -c "import flask; print('Flask OK')"
python3 -c "from langchain_community.llms import Tongyi; print('LangChain OK')"
```

**查看详细错误：**
```bash
tail -n 50 travel_web.log
```

### Q2: 端口被占用？

修改 `app.py` 中的端口：
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # 改为其他端口
```

### Q3: API 密钥配置错误？

检查 `.env` 文件：
```bash
cat .env | grep DASHSCOPE_API_KEY
```

确保密钥正确无误。

### Q4: 如何查看运行日志？

```bash
# 实时查看日志
tail -f travel_web.log

# 查看最近 50 行
tail -n 50 travel_web.log

# 搜索错误
grep -i error travel_web.log
```

### Q5: 如何停止服务？

**前台运行：** 按 `Ctrl+C`

**后台运行：** 
```bash
./stop_travel_web.sh
```

或手动杀死进程：
```bash
pkill -f app.py
```

## 🔄 更新系统

```bash
# 拉取最新代码
git pull

# 重装依赖（如有更新）
./install_dependencies.sh
./install_web_dependencies.sh

# 重启服务
./stop_travel_web.sh
./start_travel_web_bg.sh
```

## 📊 系统监控

### 查看进程状态

```bash
ps aux | grep app.py
```

### 查看端口占用

```bash
lsof -i :5000
```

### 查看资源使用

```bash
top -pid $(cat .travel_web.pid)
```

## 🛡️ 安全建议

1. **保护 API 密钥**: 不要将 `.env` 文件提交到版本控制系统
2. **限制访问**: 生产环境建议配置防火墙规则
3. **使用 HTTPS**: 部署时配置 SSL 证书
4. **定期更新**: 保持依赖库为最新版本

## 📞 技术支持

遇到问题？
- 查看日志: `tail -f travel_web.log`
- 查看文档: `README.md` 和 `TRAVEL_README.md`
- 检查配置: `.env` 文件

## 📚 相关文档

- [项目 README](README.md)
- [旅游系统说明](TRAVEL_README.md)
- [启动脚本说明](START_TRAVEL_SYSTEM.md)
- [更新日志](CHANGELOG.md)

---

**祝你使用愉快！🎉**



