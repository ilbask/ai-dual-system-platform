# ⚡ 快速参考卡片

## 🎯 系统概览

| 系统 | 端口 | 启动命令 | 访问地址 |
|-----|------|---------|---------|
| 🌏 旅游推荐 | 5001 | `./scripts/deployment/start_travel_web_bg.sh` | http://localhost:5001 |
| 📈 股票分析 | 5002 | `./scripts/start_stock_analysis.sh` | http://localhost:5002 |
| 🔧 所有服务 | 5001+5002 | `./scripts/start_all_services.sh` | 两个地址 |

---

## 📚 文档快速索引

### 新手必读（5 分钟）

| 文档 | 用途 | 阅读时间 |
|-----|------|---------|
| [GETTING_STARTED.md](GETTING_STARTED.md) | 5 分钟快速开始 ⭐ | 5 分钟 |
| [STOCK_QUICKSTART.md](STOCK_QUICKSTART.md) | 股票系统快速开始 | 3 分钟 |

### 完整指南（30 分钟）

| 文档 | 用途 | 阅读时间 |
|-----|------|---------|
| [README.md](README.md) | 项目主文档 ⭐ | 15 分钟 |
| [STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md) | 股票系统完整指南 | 15 分钟 |

### 部署文档（1 小时）

| 文档 | 用途 | 阅读时间 |
|-----|------|---------|
| [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) | 通用部署指南 ⭐ | 30 分钟 |
| [MINIPROGRAM_DEPLOY.md](MINIPROGRAM_DEPLOY.md) | 小程序部署 | 30 分钟 |

### 技术文档

| 文档 | 用途 |
|-----|------|
| [API_REFERENCE.md](API_REFERENCE.md) | API 接口文档 |
| [FEATURES_OVERVIEW.md](FEATURES_OVERVIEW.md) | 功能总览 |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | 项目总结 |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | 项目结构 |

### 使用文档

| 文档 | 用途 |
|-----|------|
| [USER_MANUAL.md](USER_MANUAL.md) | 用户手册 |
| [STOCK_DEMO.md](STOCK_DEMO.md) | 使用演示 |

---

## 🔧 常用命令

### 启动服务

```bash
# 启动所有服务
./scripts/start_all_services.sh

# 启动旅游系统
./scripts/deployment/start_travel_web_bg.sh

# 启动股票系统
./scripts/start_stock_analysis.sh
```

### 停止服务

```bash
# 停止所有服务
./scripts/stop_all_services.sh

# 停止旅游系统
./scripts/deployment/stop_travel_web.sh

# 停止股票系统
./scripts/stop_stock_analysis.sh
```

### 查看日志

```bash
# 旅游系统
tail -f logs/travel_web.log

# 股票系统
tail -f logs/stock_analysis.log
```

### 测试组件

```bash
# 旅游系统
python3 travel_advisor.py

# 股票系统
python3 stock_analysis/analyzers/stock_analyzer.py
```

---

## 🎯 使用示例

### 旅游推荐

**输入：**
```
云南7天深度游，预算5000元，喜欢自然风光
```

**输出：**
- 总体推荐
- 5 个平台推荐
- HTML 网页

### 股票分析

**输入：**
```
股票代码：600519
股票名称：贵州茅台
```

**输出：**
- 实时行情
- 交易建议
- AI 分析
- 新闻资讯

---

## 📊 API 快速参考

### 旅游推荐 API

```bash
# 获取旅游建议
curl -X POST http://localhost:5001/api/advice \
  -H "Content-Type: application/json" \
  -d '{"query": "北京3天2夜，预算2000元"}'

# 获取缓存统计
curl http://localhost:5001/api/cache/stats
```

### 股票分析 API

```bash
# 分析股票
curl -X POST http://localhost:5001/api/stock/analyze \
  -H "Content-Type: application/json" \
  -d '{"stock_code": "600519", "stock_name": "贵州茅台"}'

# 获取实时数据
curl http://localhost:5001/api/stock/realtime/600519

# 获取热门股票
curl http://localhost:5001/api/stock/popular
```

---

## 🐛 快速故障排除

### 问题：服务启动失败

```bash
# 检查端口
lsof -i :5001
lsof -i :5002

# 停止占用进程
kill -9 <PID>

# 重新启动
./scripts/start_all_services.sh
```

### 问题：AI 调用失败

```bash
# 检查 API Key
cat .env | grep DASHSCOPE_API_KEY

# 查看日志
tail -f logs/*.log
```

### 问题：小程序无法连接

1. 确认后端服务已启动
2. 勾选"不校验合法域名"
3. 检查 `app.js` 中的 `apiBase`

---

## 📞 获取帮助

### 文档
- 快速开始：[GETTING_STARTED.md](GETTING_STARTED.md)
- 用户手册：[USER_MANUAL.md](USER_MANUAL.md)
- 完整指南：[STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md)

### 测试
```bash
./scripts/init_stock_system.sh
```

### 日志
```bash
tail -f logs/*.log
```

---

**创建时间：** 2026-01-28  
**版本：** v2.0.0  
**状态：** ✅ 完整可用
