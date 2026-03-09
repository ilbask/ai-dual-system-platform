# 🌏 乐易游 + 📈 智能股票分析 - AI 双系统平台

基于 **AI 大模型**（阿里千问 / Genspark）的智能旅行规划 + 股票分析双系统

> 📚 **文档导航：** [完整导航](DOCUMENTATION.md) | [快速索引](DOCS_INDEX.md) | [文档地图](DOCS_MAP.md)  
> 📊 **53+ 个文档，11000+ 行，4 个专题目录**  
> 🆕 **新增股票分析系统** - [快速开始](STOCK_QUICKSTART.md) | [完整指南](STOCK_ANALYSIS_GUIDE.md) | [使用演示](STOCK_DEMO.md)

---

## 📋 项目概述

本项目包含两个独立的 AI 智能系统：

### 🌏 乐易游 - 智能旅游推荐系统

集成了人工智能和多平台旅游数据的智能旅行推荐系统。通过整合小红书、马蜂窝、携程、去哪儿、驴妈妈等主流旅游平台的真实用户评价，结合先进的 AI 大模型智能分析能力，为用户提供个性化、全面的旅行建议。

### 📈 智能股票分析系统

AI 驱动的股票分析和预测工具，结合实时股价数据、成交量信息、国内外新闻、宏观经济指标，为投资者提供全面的分析和交易建议。**本系统仅供参考，不构成投资建议。**

### ✨ 核心功能

#### 🌏 旅游推荐系统
- 🤖 **多 AI 引擎**：支持阿里千问和 Genspark（GPT-4.1/Claude/Gemini 等）
- 🌐 **多平台整合**：聚合5大主流旅游平台的真实数据
- 💻 **Web 可视化界面**：简洁美观的交互式 Web 应用
- 📊 **综合对比**：一次查询获取多个平台的推荐结果
- 🎯 **精准匹配**：根据预算、偏好、人群提供最佳方案
- 🔍 **联网搜索**：Genspark 支持实时联网获取最新旅游信息
- ⚡ **两层缓存**：智能语义匹配，80% 相似度即命中，大幅提升响应速度
- 🎨 **HTML 网页生成**：一键生成精美的旅游行程网页

#### 📈 股票分析系统
- 📊 **实时数据监控**：股价、成交量、涨跌幅实时追踪（腾讯财经/东方财富）
- 🔍 **智能输入**：支持股票代码或名称输入（如：600519、贵州茅台、AAPL、苹果）
- 🎯 **实时搜索**：输入时自动搜索匹配股票，智能补全
- 📰 **新闻分析**：国内外财经新闻、股票相关新闻智能解读
- 🌐 **宏观分析**：GDP、CPI、利率等宏观指标综合评估
- 🌍 **国际形势分析**：地缘政治、全球经济、国际贸易、货币市场、全球股市
- 🤖 **AI 智能分析**：技术面、基本面、资金面、国际因素多维度分析
- 💡 **交易建议**：买入/观望/谨慎建议，含止损止盈价格
- 📱 **独立页面**：与旅游系统分离，独立运行（端口 5002）
- 🗂️ **丰富股票库**：内置 50+ 常见 A股和美股，支持中英文名称

### 🧠 AI 引擎对比

| 特性 | 阿里千问 | Genspark |
|-----|---------|----------|
| **模型** | qwen-turbo | GPT-4.1/Claude-4/Gemini-2.5 等 |
| **联网搜索** | ❌ | ✅ 支持 `-search` 模式 |
| **官方 API** | ✅ 官方支持 | ⚠️ 通过 Genspark2API 中间层 |
| **中文优化** | ✅ 专门优化 | ✅ 优秀 |
| **部署难度** | 简单（仅需 API Key） | 中等（需要 Docker） |
| **适用场景** | 日常对话、离线场景 | 实时数据、探索性查询 |

### 🎨 小程序信息

- **名称**：乐易游
- **简介**：AI 智能旅游推荐，整合多平台真实攻略
- **图标**：`static/images/miniprogram_icon_v2.png`（推荐）

---

## 🚀 快速开始

### 系统选择

本项目包含两个独立系统，可以分别或同时运行：

| 系统 | 端口 | 快速开始 | 完整文档 |
|-----|------|---------|---------|
| 🌏 **旅游推荐** | 5001 | 见下方 | [DOCUMENTATION.md](DOCUMENTATION.md) |
| 📈 **股票分析** | 5002 | [STOCK_QUICKSTART.md](STOCK_QUICKSTART.md) | [STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md) |

---

### 🌏 旅游推荐系统 - 快速开始

#### 1. 环境准备

**系统要求**：
- Python 3.9+
- macOS / Linux / Windows
- Docker（可选，仅 Genspark 需要）

**依赖安装**：
```bash
cd scripts/installation
./install_dependencies.sh
./install_web_dependencies.sh

# 可选：安装缓存增强功能（推荐）
pip3 install -r requirements_cache.txt
```

#### 2. 配置 API 密钥

**方案 A：使用阿里千问（推荐新手）**

```bash
# 1. 复制环境变量模板
cp env_template.txt .env

# 2. 编辑 .env 文件
# 阿里通义千问 API 密钥
DASHSCOPE_API_KEY=sk-your-api-key-here
USE_GENSPARK=false
```

> 💡 获取 API 密钥：访问 [阿里云-通义千问](https://dashscope.console.aliyun.com/)

#### 方案 B：使用 Genspark（更多模型选择）

```bash
# 1. 部署 Genspark2API（详见下方 Genspark 集成指南）
docker run -d --name genspark2api \
  -p 7055:7055 \
  -e GS_COOKIE="session_id=你的cookie" \
  -e API_SECRET="your_secret_key" \
  deanxv/genspark2api:latest

# 2. 编辑 .env 文件
USE_GENSPARK=true
GENSPARK_API_KEY=your_secret_key
GENSPARK_BASE_URL=http://localhost:7055/v1
GENSPARK_MODEL=gpt-4.1
```

> 📖 详细配置：查看 [Genspark 集成指南](docs/GENSPARK_INTEGRATION.md)

#### 3. 启动服务

```bash
cd scripts/deployment

# 前台运行（便于调试）
./start_travel_web.sh

# 后台运行（生产环境）
./start_travel_web_bg.sh

# 停止服务
./stop_travel_web.sh
```

#### 4. 访问应用

打开浏览器访问：
```
http://localhost:5001
```

---

### 📈 股票分析系统 - 快速开始

#### 1. 安装依赖

```bash
pip3 install -r requirements_stock.txt
```

#### 2. 启动服务

```bash
./scripts/start_stock_analysis.sh
```

#### 3. 访问应用

打开浏览器访问：
```
http://localhost:5002
```

**详细文档：** [STOCK_QUICKSTART.md](STOCK_QUICKSTART.md) | [STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md)

---

## 📁 项目结构

```
LLM_integrated/
├── 📄 README.md                    # 项目主文档
│
├── 🌏 旅游推荐系统
│   ├── 📄 app.py                       # Flask Web 应用入口
│   ├── 📄 app_miniprogram.py           # 小程序后端 API
│   ├── 📄 travel_advisor.py            # 旅游建议核心逻辑
│   ├── 📄 cache_manager.py             # 两层缓存管理器
│   ├── 📄 prompt_optimizer.py          # 提示词优化器
│   ├── 📄 genspark_integration.py      # Genspark AI 集成
│   └── 📁 templates/                   # HTML 模板
│       └── index.html                  # Web 应用主页面
│
├── 📈 股票分析系统
│   ├── 📄 app_stock.py                 # 股票分析 Web API
│   ├── 📁 stock_analysis/              # 股票分析模块
│   │   ├── data_fetchers/              # 数据获取器
│   │   │   ├── stock_data.py           # 股票数据获取
│   │   │   └── news_fetcher.py         # 新闻数据获取
│   │   └── analyzers/                  # 分析器
│   │       └── stock_analyzer.py       # AI 股票分析器
│   ├── 📁 templates/
│   │   └── stock_analysis.html         # 股票分析页面
│   └── 📄 requirements_stock.txt       # 股票系统依赖
│
├── 📁 miniprogram/                 # 微信小程序（旅游 + 股票）
│   ├── app.json                    # 全局配置
│   ├── app.js                      # 全局逻辑
│   ├── app.wxss                    # 全局样式
│   └── pages/
│       ├── index/                  # 旅游推荐页
│       ├── result/                 # 旅游结果页
│       ├── stock/                  # 股票分析页
│       └── history/                # 历史记录页
│
├── 📁 templates/                   # HTML 模板
│   ├── index.html                  # 旅游推荐页面
│   └── stock_analysis.html         # 股票分析页面
│
├── 📁 static/                      # 静态资源
│   └── images/                     # 图片资源
│       ├── miniprogram_icon_v1.png # 小程序图标-方案1
│       ├── miniprogram_icon_v2.png # 小程序图标-方案2（推荐）
│       └── miniprogram_icon_v3.png # 小程序图标-方案3
│
├── 📁 scripts/                     # 脚本文件
│   ├── installation/               # 安装脚本
│   │   ├── install_dependencies.sh       # 安装 Python 依赖
│   │   └── install_web_dependencies.sh   # 安装 Web 依赖
│   ├── deployment/                 # 旅游系统部署脚本
│   │   ├── start_travel_web.sh           # 启动服务（前台）
│   │   ├── start_travel_web_bg.sh        # 启动服务（后台）
│   │   └── stop_travel_web.sh            # 停止服务
│   ├── start_stock_analysis.sh     # 启动股票系统 🆕
│   ├── stop_stock_analysis.sh      # 停止股票系统 🆕
│   ├── init_stock_system.sh        # 初始化股票系统 🆕
│   ├── start_all_services.sh       # 启动所有服务 🆕
│   └── stop_all_services.sh        # 停止所有服务 🆕
│
├── 📁 docs/                        # 文档
│   ├── QUICK_START_WEB.md          # Web 应用快速开始指南
│   ├── START_TRAVEL_SYSTEM.md      # 旅游系统详细说明
│   ├── CACHE_SYSTEM.md             # 缓存系统文档
│   ├── GENSPARK_INTEGRATION.md     # Genspark 集成文档
│   └── HTML_GENERATION_GUIDE.md    # HTML 生成功能指南
│
├── 📁 logs/                        # 日志文件
│   ├── llm_agent.log               # AI 代理日志
│   └── travel_web.log              # Web 服务日志
│
└── 📁 archive/                     # 归档文件（可删除）
    ├── old_llm_comparison/         # 旧的 LLM 对比工具
    ├── test_files/                 # 测试文件
    └── docs/                       # 旧文档
```

---

## 🛠️ 技术栈

### 后端
- **Python 3.12**
- **Flask 2.3+** - Web 框架
- **LangChain** - AI 应用开发框架
- **Alibaba Tongyi (千问)** - 大语言模型

### 前端
- **HTML5 / CSS3 / JavaScript**
- **响应式设计** - 支持移动端和桌面端

### 数据源
- 小红书（Xiaohongshu）
- 马蜂窝（Mafengwo）
- 携程（Ctrip）
- 去哪儿（Qunar）
- 驴妈妈（Lvmama）

---

## 📖 使用示例

### 1. 基础查询
```
输入：北京三日游推荐
```

系统将返回：
- 🤖 **AI 综合建议**：基于千问 AI 的智能分析
- 📱 **小红书推荐**：真实用户的旅游分享
- 🗺️ **马蜂窝攻略**：详细的旅游攻略
- ✈️ **携程/去哪儿**：酒店、机票信息
- 🎒 **驴妈妈**：景点门票和套餐

### 2. 高级查询
```
输入：2人、预算5000元、喜欢自然风光、适合拍照的周末短途游
```

系统会根据：
- 👥 人数：2人
- 💰 预算：5000元
- 🏞️ 偏好：自然风光
- 📸 需求：适合拍照
- ⏰ 时长：周末

提供最匹配的旅行方案。

---

## 🔧 配置说明

### 环境变量

在 `.env` 文件中配置：

#### 基础配置

```bash
# AI 引擎选择（false=阿里千问, true=Genspark）
USE_GENSPARK=false

# 应用配置
FLASK_ENV=production
FLASK_DEBUG=0
```

#### 阿里千问配置（默认）

```bash
# 必需配置
DASHSCOPE_API_KEY=sk-your-dashscope-api-key
```

#### 缓存系统配置

```bash
# 启用两层缓存（默认启用）
ENABLE_CACHE=true

# 相似度阈值（0.0-1.0，默认 0.8 = 80%）
CACHE_SIMILARITY_THRESHOLD=0.8
```

#### Genspark 配置（可选）

```bash
# 启用 Genspark
USE_GENSPARK=true

# Genspark API 配置
GENSPARK_API_KEY=your_api_secret_key
GENSPARK_BASE_URL=http://localhost:7055/v1

# 模型选择（可选）
GENSPARK_MODEL=gpt-4.1  # 可选：claude-sonnet-4, gemini-2.5-pro 等
```

> 📖 Genspark 详细配置：[docs/GENSPARK_INTEGRATION.md](docs/GENSPARK_INTEGRATION.md)

### 端口配置

默认端口：`5001`

修改端口：编辑 `app.py` 中的配置：
```python
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=False)
```

---

## ⚡ 两层缓存系统

### 什么是两层缓存？

智能缓存系统通过**向量数据库**实现语义相似度匹配，显著提升性能：

```
用户输入 → [第一层缓存] → 优化提示词 → [第二层缓存] → AI 结果
```

### 核心优势

| 优势 | 说明 |
|------|------|
| ⚡ **性能提升** | 缓存命中时，响应时间从 30-60 秒降至 < 1 秒 |
| 💰 **成本节省** | 减少 AI API 调用次数，节省 API 费用 |
| 🎯 **智能匹配** | 基于语义相似度（80% 阈值），而非精确匹配 |
| 🔄 **自动管理** | 自动保存和加载，无需手动维护 |

### 快速开始

#### 1. 启用缓存（默认已启用）

```bash
# .env 配置
ENABLE_CACHE=true
CACHE_SIMILARITY_THRESHOLD=0.8
```

#### 2. 安装增强功能（可选，推荐）

```bash
# 安装 Sentence Transformers 获得更准确的语义匹配
pip3 install -r requirements_cache.txt
```

#### 3. 查看缓存统计

**Web 界面**：访问 `http://localhost:5001`，页面底部自动显示缓存统计

**命令行**：
```bash
python3 scripts/manage_cache.py
```

**API 接口**：
```bash
curl http://localhost:5001/api/cache/stats
```

### 工作原理示例

#### 首次查询（缓存未命中）
```
用户："想去北京玩5天，带父母"
  ↓ 第一层缓存 ❌ 未命中
  ↓ 优化提示词（2 秒）
  ↓ 第二层缓存 ❌ 未命中
  ↓ 调用 AI（45 秒）
  ↓ 返回结果
总耗时：47 秒
```

#### 相似查询（缓存命中）
```
用户："北京5天游，带着父母去"
  ↓ 第一层缓存 ✅ 命中（相似度 85%）
  ↓ 第二层缓存 ✅ 命中（相似度 92%）
  ↓ 直接返回结果
总耗时：< 0.5 秒 ⚡
节省：47 秒 + 1 次 API 调用 💰
```

### 管理缓存

```bash
# 查看统计
python3 scripts/manage_cache.py

# 清空缓存（Web 界面）
点击页面底部的"清空缓存"按钮

# 清空缓存（API）
curl -X POST http://localhost:5001/api/cache/clear
```

> 📖 **完整文档：[docs/cache/](docs/cache/) - 12 个文档，3900+ 行**
> 
> 快速链接：
> - 🚀 [立即开始](docs/cache/START_WITH_CACHE.md) - 3 分钟体验
> - 📖 [使用指南](docs/cache/CACHE_USAGE_GUIDE.md) - 详细教程
> - 🔍 [快速参考](docs/cache/CACHE_QUICK_REF.md) - 常用命令
> - 📘 [系统文档](docs/cache/CACHE_SYSTEM.md) - 完整说明

---

## 🌟 Genspark AI 集成

### 为什么选择 Genspark？

- ✅ **多模型支持**：GPT-4.1、Claude-4、Gemini-2.5、DeepSeek-V3 等
- ✅ **联网搜索**：实时获取最新旅游信息（添加 `-search` 后缀）
- ✅ **更强大的推理能力**：适合复杂的旅行规划场景
- ✅ **灵活切换**：可根据需求选择不同模型

### 支持的模型

#### OpenAI 系列
- `gpt-4.1` - GPT-4.1（推荐，平衡性能）
- `gpt-5` - GPT-5
- `o1`, `o3` - 推理增强模型

#### Claude 系列
- `claude-opus-4` - Claude Opus 4（最强大）
- `claude-sonnet-4` - Claude Sonnet 4（推荐，速度快）

#### Gemini 系列
- `gemini-2.5-pro` - Gemini 2.5 Pro（推荐）
- `gemini-2.5-flash` - Gemini 2.5 Flash（速度快）

#### DeepSeek 系列
- `deep-seek-v3` - DeepSeek V3
- `deep-seek-r1` - DeepSeek R1（推理模型）

#### 联网搜索
在任意模型后加 `-search` 启用联网：
- `gpt-4.1-search`
- `claude-sonnet-4-search`
- `gemini-2.5-pro-search`

### 快速部署 Genspark2API

```bash
# 1. 获取 Genspark Cookie（参考完整指南）
# 访问 https://www.genspark.ai，F12 → Network → 复制 session_id

# 2. Docker 部署
docker run -d --name genspark2api \
  -p 7055:7055 \
  -e GS_COOKIE="session_id=你的cookie" \
  -e API_SECRET="your_secret_key" \
  deanxv/genspark2api:latest

# 3. 配置环境变量
echo "USE_GENSPARK=true" >> .env
echo "GENSPARK_API_KEY=your_secret_key" >> .env

# 4. 重启服务
./scripts/deployment/stop_travel_web.sh
./scripts/deployment/start_travel_web_bg.sh
```

📖 **完整指南**：[docs/GENSPARK_INTEGRATION.md](docs/GENSPARK_INTEGRATION.md)

### 使用示例

```python
from travel_advisor import TravelAdvisor

# 使用阿里千问（默认）
advisor = TravelAdvisor()

# 使用 Genspark GPT-4.1
advisor = TravelAdvisor(use_genspark=True, genspark_model="gpt-4.1")

# 使用 Claude Sonnet 4
advisor = TravelAdvisor(use_genspark=True, genspark_model="claude-sonnet-4")

# 使用联网搜索模式
advisor = TravelAdvisor(use_genspark=True, genspark_model="gemini-2.5-pro-search")

# 获取建议
advice = advisor.get_travel_advice("北京三日游")
```

---

## 🐛 故障排查

### 1. 端口被占用

**错误**：`Address already in use`

**解决**：
```bash
# 查看占用端口的进程
lsof -i :5001

# 杀死进程
kill -9 <PID>

# 或使用停止脚本
cd scripts/deployment
./stop_travel_web.sh
```

### 2. API 密钥错误

**错误**：`阿里千问初始化失败`

**解决**：
1. 检查 `.env` 文件中的 `DASHSCOPE_API_KEY` 是否正确
2. 确认 API 密钥有效且有足够的调用额度
3. 访问 [阿里云控制台](https://dashscope.console.aliyun.com/) 检查密钥状态

### 3. 依赖安装失败

**错误**：`ModuleNotFoundError: No module named 'xxx'`

**解决**：
```bash
cd scripts/installation
./install_dependencies.sh
./install_web_dependencies.sh

# 或手动安装
pip3 install -r requirements.txt
```

### 4. Genspark 连接失败

**错误**：`Genspark API 调用失败: Connection refused`

**解决**：
```bash
# 1. 检查 Genspark2API 是否运行
docker ps | grep genspark2api

# 2. 如果未运行，启动服务
docker-compose -f docker-compose.genspark.yml up -d

# 3. 查看服务日志
docker logs genspark2api

# 4. 检查端口是否可访问
curl http://localhost:7055
```

### 5. Genspark Cookie 失效

**错误**：`401 Unauthorized`

**解决**：
1. 重新访问 https://www.genspark.ai 并登录
2. 按 F12 → Network → 获取新的 session_id
3. 更新 `docker-compose.genspark.yml` 中的 `GS_COOKIE`
4. 重启服务：
   ```bash
   docker-compose -f docker-compose.genspark.yml restart
   ```

### 6. 模型不可用

**错误**：`Model not found`

**解决**：
1. 检查 `GENSPARK_MODEL` 拼写
2. 参考支持的模型列表（README 中）
3. 使用默认模型测试：
   ```bash
   echo "GENSPARK_MODEL=gpt-4.1" >> .env
   ```

### 7. 查看日志

```bash
# 查看 Web 服务日志
tail -f logs/travel_web.log

# 查看 AI 代理日志
tail -f logs/llm_agent.log
```

---

## 📊 性能优化

### 1. 响应速度优化
- 使用缓存机制减少重复查询
- 异步处理数据获取
- 优化 AI 模型参数

### 2. 资源使用优化
- 限制并发请求数量
- 设置请求超时时间
- 使用连接池复用

---

## 🗑️ 清理归档文件

归档目录 `archive/` 包含旧版本的代码和测试文件，如果确认不需要，可以删除：

```bash
# 删除归档目录（谨慎操作）
rm -rf archive/

# 或者只删除特定内容
rm -rf archive/old_llm_comparison/  # 删除旧的 LLM 对比工具
rm -rf archive/test_files/          # 删除测试文件
```

**归档内容说明**：
- `archive/old_llm_comparison/` - 旧的多模型对比工具（已废弃）
- `archive/test_files/` - 测试脚本和测试图片
- `archive/docs/` - 旧版文档

---

## 🔄 版本历史

### v2.0.0（当前版本）- 智能旅游推荐系统
- ✅ 重构为专注的旅游推荐系统
- ✅ 整合 5 大旅游平台数据
- ✅ 优化目录结构
- ✅ 改进 Web 界面
- ✅ 添加小程序图标

### v1.0.0 - LLM 对比工具
- ✅ 多大模型对比功能
- ✅ 支持多个国内 LLM
- ✅ 可视化评分系统
- ⚠️ 已归档到 `archive/old_llm_comparison/`

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

### 开发环境设置
```bash
# 克隆项目
git clone <repository-url>
cd LLM_integrated

# 安装依赖
cd scripts/installation
./install_dependencies.sh
./install_web_dependencies.sh

# 启动开发服务器
cd ../deployment
./start_travel_web.sh
```

---

## 📝 许可证

MIT License

---

## 📞 联系方式

如有问题或建议，请通过以下方式联系：

- 📧 Email: your-email@example.com
- 💬 Issue: [GitHub Issues](https://github.com/your-repo/issues)

---

## 🙏 致谢

感谢以下开源项目和服务：

- [LangChain](https://www.langchain.com/) - AI 应用开发框架
- [Alibaba Cloud](https://www.aliyun.com/) - 通义千问 AI 服务
- [Flask](https://flask.palletsprojects.com/) - Python Web 框架
- 各旅游平台提供的数据支持

---

**让旅行更简单，让快乐更容易！** 🎉
