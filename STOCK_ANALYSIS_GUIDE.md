# 📈 智能股票分析系统 - 完整指南

## 🎯 系统概述

智能股票分析系统是一个 AI 驱动的股票分析和预测工具，结合实时股价数据、成交量信息、国内外新闻、宏观经济指标，为投资者提供全面的分析和交易建议。

### 核心功能

- 📊 **实时数据监控** - 股价、成交量、涨跌幅
- 📰 **新闻分析** - 国内外财经新闻、股票相关新闻
- 🌐 **宏观分析** - GDP、CPI、利率等宏观指标
- 🤖 **AI 智能分析** - 技术面、基本面、资金面综合分析
- 💡 **交易建议** - 买入/观望/谨慎建议，止损止盈价
- 📱 **多端支持** - Web 网页 + 微信小程序

---

## 🚀 快速开始

### Web 版本

#### 1. 安装依赖

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
pip3 install -r requirements_stock.txt
```

#### 2. 配置环境变量

确保 `.env` 文件中配置了阿里千问 API Key：

```bash
DASHSCOPE_API_KEY=your_api_key_here
```

#### 3. 启动服务

```bash
# 方式 1：使用启动脚本（推荐）
./scripts/start_stock_analysis.sh

# 方式 2：直接运行
python3 app_stock.py
```

#### 4. 访问应用

打开浏览器访问：
```
http://localhost:5002
```

### 小程序版本

#### 1. 启动后端服务

```bash
./scripts/start_stock_analysis.sh
```

#### 2. 打开微信开发者工具

1. 导入项目：`miniprogram/` 目录
2. 在"详情"中勾选"不校验合法域名"
3. 切换到"股票"标签页
4. 开始使用

---

## 📁 项目结构

```
LLM_integrated/
├── stock_analysis/                 # 股票分析模块
│   ├── data_fetchers/              # 数据获取器
│   │   ├── stock_data.py           # 股票数据获取
│   │   └── news_fetcher.py         # 新闻数据获取
│   └── analyzers/                  # 分析器
│       └── stock_analyzer.py       # AI 股票分析器
│
├── app_stock.py                    # 股票分析 Web API
├── templates/
│   └── stock_analysis.html         # 股票分析页面
│
├── miniprogram/
│   └── pages/
│       └── stock/                  # 小程序股票页面
│           ├── stock.wxml
│           ├── stock.wxss
│           ├── stock.js
│           └── stock.json
│
└── scripts/
    ├── start_stock_analysis.sh     # 启动脚本
    └── stop_stock_analysis.sh      # 停止脚本
```

---

## 🎨 功能详解

### 1. 实时数据监控

**获取信息：**
- 当前价格
- 开盘价、收盘价
- 最高价、最低价
- 成交量（手）
- 成交额（元）
- 涨跌幅（%）

**数据来源：**
- A 股：新浪财经 API
- 美股：模拟数据（可接入 Yahoo Finance）

### 2. 新闻分析

**新闻类型：**
- **股票相关新闻** - 公司公告、机构观点、资金动向
- **财经要闻** - 宏观政策、市场动态、行业新闻
- **国际新闻** - 美联储、欧洲央行、国际市场

**新闻来源：**
- 国内：新华社、证券时报、财联社、东方财富
- 国际：路透社、彭博社、CNBC

### 3. 宏观经济指标

**国内指标：**
- GDP 增速
- CPI / PPI
- PMI（制造业采购经理指数）
- 失业率
- M2 货币供应量
- 外汇储备

**国际指标：**
- 美国 GDP、CPI、失业率
- 美联储利率
- 欧元区 GDP、CPI
- 原油价格
- 黄金价格

### 4. 技术指标

- **均线系统** - MA5, MA10, MA20, MA60
- **RSI** - 相对强弱指标
- **MACD** - 平滑异同移动平均线
- **KDJ** - 随机指标
- **量比** - 成交量比率
- **换手率** - 股票流通性指标

### 5. AI 智能分析

**分析维度：**
1. **技术面分析** - 趋势判断、支撑位、压力位
2. **基本面分析** - 结合新闻和宏观环境
3. **资金面分析** - 成交量、换手率、资金流向
4. **风险提示** - 潜在风险点
5. **综合评价** - 整体投资价值评估

### 6. 交易建议

**建议类型：**
- **买入** - 多项指标向好，建议买入
- **观望** - 指标中性，建议观望
- **谨慎** - 风险较大，建议谨慎

**包含信息：**
- 操作建议
- 信心度（高/中/低）
- 止损价格
- 止盈价格
- 仓位建议
- 理由说明

---

## 🔧 API 接口文档

### 基础信息

- **Base URL**: `http://localhost:5002/api`
- **Content-Type**: `application/json`
- **端口**: 5002（与旅游推荐系统的 5001 端口分开）

### 统一响应格式

**成功响应：**
```json
{
  "code": 200,
  "message": "success",
  "data": { ... },
  "timestamp": "2026-01-28T10:00:00"
}
```

**错误响应：**
```json
{
  "code": 400,
  "message": "错误信息",
  "data": null,
  "timestamp": "2026-01-28T10:00:00"
}
```

### 接口列表

#### 1. 分析股票

```
POST /api/stock/analyze
```

**请求：**
```json
{
  "stock_code": "600519",
  "stock_name": "贵州茅台"
}
```

**响应：**
```json
{
  "code": 200,
  "message": "分析完成",
  "data": {
    "stock_info": {
      "code": "600519",
      "name": "贵州茅台",
      "current_price": 1650.50,
      "change_percent": 2.35,
      "volume": 5000000,
      "amount": 8250000000
    },
    "technical_indicators": {
      "ma5": 1640.0,
      "ma10": 1635.0,
      "rsi": 65.5,
      "macd": 0.5
    },
    "stock_news": [...],
    "financial_news": [...],
    "macro_indicators": {...},
    "ai_analysis": "AI 分析内容...",
    "trading_suggestion": {
      "action": "买入",
      "confidence": "较高",
      "stop_loss": 1567.98,
      "take_profit": 1815.55,
      "reasons": [...]
    }
  }
}
```

#### 2. 获取实时数据

```
GET /api/stock/realtime/{stock_code}
```

#### 3. 获取财经新闻

```
GET /api/stock/news?limit=10
```

#### 4. 获取宏观指标

```
GET /api/stock/macro
```

#### 5. 获取热门股票

```
GET /api/stock/popular
```

---

## 💡 使用示例

### 示例 1：分析 A 股

**输入：**
- 股票代码：`600519`
- 股票名称：`贵州茅台`

**输出：**
- 实时价格：¥1650.50
- 涨跌幅：+2.35%
- 成交量：500 万手
- AI 建议：买入
- 止损价：¥1567.98
- 止盈价：¥1815.55

### 示例 2：分析美股

**输入：**
- 股票代码：`AAPL`
- 股票名称：`苹果`

**输出：**
- 实时价格：$185.50
- 涨跌幅：+1.25%
- AI 建议：观望
- 相关新闻：最新产品发布、财报分析等

---

## 🎯 分析逻辑

### 数据收集

```
1. 实时股票数据
   ├── 价格信息（当前价、开盘价、最高价、最低价）
   ├── 成交信息（成交量、成交额）
   └── 涨跌信息（涨跌额、涨跌幅）

2. 技术指标
   ├── 均线系统（MA5, MA10, MA20, MA60）
   ├── 动量指标（RSI, MACD, KDJ）
   └── 成交指标（量比、换手率）

3. 新闻信息
   ├── 股票相关新闻（公司公告、机构观点）
   ├── 财经要闻（政策、市场、行业）
   └── 国际新闻（美联储、国际市场）

4. 宏观指标
   ├── 国内指标（GDP、CPI、PMI）
   └── 国际指标（美联储利率、黄金、原油）
```

### AI 分析流程

```
1. 数据整合
   ├── 实时数据
   ├── 技术指标
   ├── 新闻信息
   └── 宏观指标

2. AI 分析
   ├── 技术面分析（趋势、支撑位、压力位）
   ├── 基本面分析（新闻、宏观环境）
   ├── 资金面分析（成交量、换手率）
   ├── 风险提示
   └── 综合评价

3. 交易建议生成
   ├── 规则引擎评分
   ├── 生成操作建议
   ├── 计算止损止盈
   └── 仓位建议
```

---

## 🔒 风险提示

### ⚠️ 重要声明

1. **本系统仅供参考，不构成投资建议**
2. **股市有风险，投资需谨慎**
3. **请根据自身情况做出投资决策**
4. **建议咨询专业投资顾问**

### 免责声明

- 本系统提供的分析和建议仅供参考
- 投资决策应由投资者自行判断
- 因使用本系统导致的任何损失，开发者不承担责任
- 请理性投资，控制风险

---

## 🎨 界面展示

### Web 版本

**首页：**
- 渐变色背景
- 股票代码输入框
- 热门股票快速选择
- 一键分析按钮

**结果页：**
- 实时行情卡片
- 交易建议卡片（渐变背景，颜色表示建议类型）
- 相关新闻列表
- 财经要闻列表
- 宏观指标网格
- AI 分析详情

### 小程序版本

**股票页：**
- 简洁的输入界面
- 热门股票选择
- 分析结果展示
- 一键新分析

---

## 🔧 配置说明

### 环境变量（.env）

```bash
# 阿里千问 API Key（必需）
DASHSCOPE_API_KEY=your_api_key_here

# 可选：Genspark AI
USE_GENSPARK=false
GENSPARK_API_KEY=your_genspark_key
GENSPARK_MODEL=gpt-4.1
```

### 端口配置

- **旅游推荐系统**：5001 端口
- **股票分析系统**：5002 端口

两个系统独立运行，互不干扰。

---

## 📊 数据来源

### 当前实现（演示版）

- **股票数据** - 新浪财经 API（A 股）+ 模拟数据（美股）
- **新闻数据** - 模拟数据
- **宏观指标** - 模拟数据

### 生产环境建议

#### 股票数据
- **A 股** - 新浪财经、东方财富、同花顺 API
- **美股** - Yahoo Finance API、Alpha Vantage
- **港股** - 富途、老虎证券 API

#### 新闻数据
- **国内** - 新华社、财联社、证券时报 API
- **国际** - 路透社、彭博社、CNBC API
- **爬虫** - 使用 BeautifulSoup + Newspaper3k

#### 宏观数据
- **国内** - 国家统计局、央行官网
- **国际** - 美联储、欧洲央行、世界银行

---

## 🎯 扩展功能（可选）

### 1. 接入真实数据源

#### 安装依赖

```bash
pip3 install yfinance akshare pandas numpy
```

#### 修改代码

在 `stock_data.py` 中替换模拟数据为真实 API 调用。

### 2. 技术指标计算

#### 安装 TA-Lib

```bash
# macOS
brew install ta-lib
pip3 install ta-lib

# 或使用 pandas-ta
pip3 install pandas-ta
```

#### 计算真实技术指标

使用历史数据计算 MA、RSI、MACD 等指标。

### 3. 新闻爬取

#### 安装依赖

```bash
pip3 install beautifulsoup4 lxml newspaper3k
```

#### 爬取新闻

从财经网站爬取最新新闻。

### 4. 数据可视化

#### 添加图表

```bash
pip3 install matplotlib plotly
```

#### 生成 K 线图、技术指标图等

---

## 🐛 常见问题

### Q1: 无法获取 A 股实时数据

**A:** 
1. 检查网络连接
2. 新浪财经 API 可能有访问限制
3. 可以使用其他数据源（如东方财富、同花顺）
4. 或使用模拟数据进行演示

### Q2: AI 分析速度慢

**A:** 
1. 这是正常的，AI 分析需要 30-60 秒
2. 可以启用缓存系统加速
3. 或使用更快的模型（如 qwen-turbo）

### Q3: 如何添加更多股票

**A:** 
修改 `app_stock.py` 中的 `get_popular_stocks` 函数：

```python
popular = [
    {'code': '600519', 'name': '贵州茅台', 'market': 'A股'},
    {'code': '你的股票代码', 'name': '股票名称', 'market': 'A股'},
    # 添加更多...
]
```

### Q4: 如何修改交易建议规则

**A:** 
修改 `stock_analyzer.py` 中的 `_generate_trading_suggestion` 方法，调整评分规则。

---

## 📈 性能优化

### 1. 启用缓存

股票分析系统可以复用旅游系统的缓存功能：

```python
# 在 stock_analyzer.py 中
from cache_manager import TwoLayerCacheManager

self.cache_manager = TwoLayerCacheManager(
    enable_cache=True,
    similarity_threshold=0.8
)
```

### 2. 使用 Gunicorn

```bash
gunicorn -w 4 -b 0.0.0.0:5002 app_stock:app
```

### 3. 数据缓存

对于不经常变化的数据（如宏观指标），可以缓存一段时间。

---

## 🎉 完成清单

- ✅ 股票数据获取器（`stock_data.py`）
- ✅ 新闻数据获取器（`news_fetcher.py`）
- ✅ AI 股票分析器（`stock_analyzer.py`）
- ✅ Web 后端 API（`app_stock.py`）
- ✅ Web 前端页面（`stock_analysis.html`）
- ✅ 小程序页面（`pages/stock/`）
- ✅ 启动/停止脚本
- ✅ 完整文档
- ✅ 依赖清单

---

## 📞 技术支持

### 文档
- [STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md) - 本文档
- [README.md](README.md) - 项目主文档
- [MINIPROGRAM_DEPLOY.md](MINIPROGRAM_DEPLOY.md) - 小程序部署

### 测试

```bash
# 测试股票数据获取
python3 stock_analysis/data_fetchers/stock_data.py

# 测试新闻获取
python3 stock_analysis/data_fetchers/news_fetcher.py

# 测试完整分析
python3 stock_analysis/analyzers/stock_analyzer.py
```

### 启动服务

```bash
# 启动股票分析系统
./scripts/start_stock_analysis.sh

# 停止股票分析系统
./scripts/stop_stock_analysis.sh
```

---

## 🎯 下一步

### 立即体验

1. 启动服务：`./scripts/start_stock_analysis.sh`
2. 访问：`http://localhost:5002`
3. 输入股票代码，开始分析

### 扩展功能

1. 接入真实数据源（yfinance, akshare）
2. 添加更多技术指标
3. 实现新闻爬虫
4. 添加数据可视化（K 线图）
5. 实现股票对比功能
6. 添加自选股功能

---

**创建时间：** 2026-01-28  
**版本：** v1.0.0  
**状态：** ✅ 完整可用

**⚠️ 风险提示：** 本系统仅供参考，不构成投资建议。股市有风险，投资需谨慎。
