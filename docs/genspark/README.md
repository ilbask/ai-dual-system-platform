# 🌟 Genspark AI 集成文档

## 📚 文档列表

### 1. 集成指南
📖 **[../GENSPARK_INTEGRATION.md](../GENSPARK_INTEGRATION.md)**
- Genspark AI 完整集成指南
- Docker 部署方法
- 支持的模型列表
- 配置和使用说明

### 2. 快速参考
📖 **[../GENSPARK_QUICK_REF.md](../GENSPARK_QUICK_REF.md)**
- 常用命令速查
- 配置参数说明
- 故障排查指南

### 3. 集成总结
📖 **[../GENSPARK_INTEGRATION_SUMMARY.md](../GENSPARK_INTEGRATION_SUMMARY.md)**
- 集成总结报告
- 功能特性
- 技术架构

### 4. 部署指南
📖 **[DEPLOY_GENSPARK_GUIDE.md](DEPLOY_GENSPARK_GUIDE.md)**
- 完整部署步骤
- Docker 安装
- 配置说明

### 5. 切换指南
📖 **[SWITCH_TO_GENSPARK.md](SWITCH_TO_GENSPARK.md)**
- 如何切换到 Genspark
- 配置修改
- 服务重启

### 6. 更新日志
📖 **[CHANGELOG_GENSPARK.md](CHANGELOG_GENSPARK.md)**
- 功能更新记录
- 代码变更
- 升级指南

---

## 🚀 快速开始

### 部署 Genspark2API

```bash
# 1. 获取 Cookie
访问 https://www.genspark.ai 并登录
F12 → Network → 找到 session_id

# 2. 部署 Docker
docker run -d --name genspark2api \
  -p 7055:7055 \
  -e GS_COOKIE="session_id=你的cookie" \
  -e API_SECRET="your_secret_key" \
  deanxv/genspark2api:latest

# 3. 配置 .env
USE_GENSPARK=true
GENSPARK_API_KEY=your_secret_key
GENSPARK_MODEL=gpt-4.1

# 4. 重启服务
./scripts/deployment/stop_travel_web.sh
./scripts/deployment/start_travel_web_bg.sh
```

---

## 🎯 支持的模型

### OpenAI 系列
- `gpt-4.1` - GPT-4.1（推荐）
- `gpt-5` - GPT-5
- `o1`, `o3` - 推理增强模型

### Claude 系列
- `claude-opus-4` - Claude Opus 4
- `claude-sonnet-4` - Claude Sonnet 4（推荐）

### Gemini 系列
- `gemini-2.5-pro` - Gemini 2.5 Pro（推荐）
- `gemini-2.5-flash` - Gemini 2.5 Flash

### DeepSeek 系列
- `deep-seek-v3` - DeepSeek V3
- `deep-seek-r1` - DeepSeek R1

**联网搜索：** 在模型名后添加 `-search` 后缀

---

## 📖 相关文档

- [项目主文档](../../README.md)
- [文档总览](../../DOCUMENTATION.md)
- [缓存系统](../cache/README.md)

---

**更新时间：** 2026-01-28  
**文档数量：** 6 个
