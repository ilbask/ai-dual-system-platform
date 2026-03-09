# 🚀 Genspark AI 5 分钟上手指南

## 第一步：获取 Genspark Cookie（2 分钟）

### 1.1 登录 Genspark

访问 https://www.genspark.ai 并完成登录

### 1.2 打开开发者工具

- **Windows/Linux**: 按 `F12`
- **Mac**: 按 `Command + Option + I`

### 1.3 获取 Cookie

1. 切换到 **Network（网络）** 标签
2. 在 Genspark 页面输入任意问题
3. 点击任意请求，查看 **Request Headers**
4. 找到 `Cookie` 字段
5. 复制 `session_id=xxxxx` 部分

```
示例：session_id=f9c60xxxxxxcb6d
```

---

## 第二步：部署 Genspark2API（1 分钟）

### 2.1 Docker 一键启动

```bash
docker run -d --name genspark2api \
  -p 7055:7055 \
  -e GS_COOKIE="session_id=你的cookie值" \
  -e API_SECRET="my_genspark_key" \
  deanxv/genspark2api:latest
```

### 2.2 验证服务

```bash
# 检查服务状态
docker ps | grep genspark2api

# 测试连接
curl http://localhost:7055
```

看到响应即表示成功！

---

## 第三步：配置项目（1 分钟）

### 3.1 编辑环境变量

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated

# 编辑 .env 文件
cat >> .env << 'EOF'

# ==================== Genspark 配置 ====================
USE_GENSPARK=true
GENSPARK_API_KEY=my_genspark_key
GENSPARK_BASE_URL=http://localhost:7055/v1
GENSPARK_MODEL=gpt-4.1
EOF
```

### 3.2 安装依赖（如未安装）

```bash
pip3 install langchain-openai
```

---

## 第四步：启动服务（1 分钟）

```bash
# 进入部署脚本目录
cd scripts/deployment

# 启动 Web 服务（后台运行）
./start_travel_web_bg.sh
```

---

## 第五步：开始使用！

### 5.1 访问应用

在浏览器打开：
```
http://localhost:5001
```

### 5.2 测试 Genspark

输入查询，例如：
```
推荐一个适合周末的北京周边游，预算3000元
```

你将看到由 Genspark GPT-4.1 提供的智能建议！

---

## 🎯 快速切换模型

### 方法 1：修改环境变量

```bash
# 编辑 .env
GENSPARK_MODEL=claude-sonnet-4

# 重启服务
cd scripts/deployment
./stop_travel_web.sh
./start_travel_web_bg.sh
```

### 方法 2：代码中切换

```python
from travel_advisor import TravelAdvisor

# GPT-4.1（默认）
advisor = TravelAdvisor(use_genspark=True)

# Claude Sonnet 4
advisor = TravelAdvisor(use_genspark=True, genspark_model="claude-sonnet-4")

# Gemini 联网搜索
advisor = TravelAdvisor(use_genspark=True, genspark_model="gemini-2.5-pro-search")
```

---

## 🔥 推荐模型选择

| 需求 | 推荐模型 | 设置 |
|-----|---------|------|
| **日常使用** | GPT-4.1 | `GENSPARK_MODEL=gpt-4.1` |
| **复杂规划** | Claude Opus 4 | `GENSPARK_MODEL=claude-opus-4` |
| **快速响应** | Gemini Flash | `GENSPARK_MODEL=gemini-2.5-flash` |
| **实时信息** | GPT + 搜索 | `GENSPARK_MODEL=gpt-4.1-search` |
| **中文优化** | DeepSeek V3 | `GENSPARK_MODEL=deep-seek-v3` |

---

## ⚡ 故障快速修复

### 问题 1：连接失败

```bash
# 重启 Genspark2API
docker restart genspark2api

# 查看日志
docker logs genspark2api
```

### 问题 2：Cookie 失效

```bash
# 1. 重新获取 Cookie
# 2. 停止旧服务
docker stop genspark2api
docker rm genspark2api

# 3. 用新 Cookie 启动
docker run -d --name genspark2api \
  -p 7055:7055 \
  -e GS_COOKIE="session_id=新的cookie" \
  -e API_SECRET="my_genspark_key" \
  deanxv/genspark2api:latest
```

### 问题 3：端口被占用

```bash
# 检查占用
lsof -i :7055

# 杀死进程
kill -9 <PID>

# 重新启动
docker start genspark2api
```

---

## 📚 更多资源

### 文档
- [完整集成指南](GENSPARK_INTEGRATION.md) - 详细教程
- [快速参考](GENSPARK_QUICK_REF.md) - 命令速查
- [主项目文档](../README.md) - 项目介绍

### 测试
```bash
# 运行完整测试
./scripts/test_genspark.sh

# 快速测试
python3 genspark_integration.py
```

### 相关链接
- [Genspark 官网](https://www.genspark.ai)
- [Genspark2API GitHub](https://github.com/deanxv/genspark2api)
- [LangChain 文档](https://python.langchain.com/)

---

## 🎉 完成！

你已经成功集成 Genspark AI！

现在可以：
- ✅ 使用 20+ 种先进 AI 模型
- ✅ 启用联网搜索功能
- ✅ 随时切换不同模型
- ✅ 获得更智能的旅游建议

**享受 AI 驱动的智能旅游推荐吧！** 🌏✨

---

**更新时间**：2026-01-28  
**预计完成时间**：5 分钟  
**难度**：⭐⭐ (简单)
