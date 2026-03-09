# 📈 股票分析系统 - 快速开始

## 🎯 3 步开始使用

### 第 1 步：安装依赖

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
pip3 install -r requirements_stock.txt
```

### 第 2 步：启动服务

```bash
./scripts/start_stock_analysis.sh
```

选择 `1` 前台运行（开发环境）或 `2` 后台运行（生产环境）

### 第 3 步：访问应用

#### Web 版本
打开浏览器访问：
```
http://localhost:5002
```

#### 小程序版本
1. 打开微信开发者工具
2. 导入项目：`miniprogram/` 目录
3. 切换到"股票"标签页
4. 开始分析

---

## 📊 使用示例

### 分析 A 股

**输入：**
- 股票代码：`600519`
- 股票名称：`贵州茅台`

**点击"开始分析"**

**得到结果：**
- ✅ 实时股价：¥1650.50
- ✅ 涨跌幅：+2.35%
- ✅ 成交量：500 万手
- ✅ AI 分析：技术面、基本面、资金面
- ✅ 交易建议：买入/观望/谨慎
- ✅ 止损止盈价格

### 分析美股

**输入：**
- 股票代码：`AAPL`
- 股票名称：`苹果`

**得到结果：**
- ✅ 实时数据
- ✅ 相关新闻
- ✅ AI 分析
- ✅ 交易建议

---

## 🎨 功能特点

### 1. 实时数据
- 📊 股价、成交量、涨跌幅
- 📈 开盘价、最高价、最低价
- 💰 成交额

### 2. 新闻分析
- 📰 股票相关新闻
- 🌐 财经要闻
- 🌍 国际市场动态

### 3. 宏观指标
- 🇨🇳 国内：GDP、CPI、PMI
- 🇺🇸 国际：美联储利率、黄金、原油

### 4. AI 分析
- 🤖 技术面分析
- 📊 基本面分析
- 💵 资金面分析
- ⚠️ 风险提示

### 5. 交易建议
- 💡 操作建议（买入/观望/谨慎）
- 📈 止损止盈价格
- 📊 仓位建议
- 📝 理由说明

---

## 🔧 常用命令

### 启动服务
```bash
./scripts/start_stock_analysis.sh
```

### 停止服务
```bash
./scripts/stop_stock_analysis.sh
```

### 查看日志
```bash
tail -f logs/stock_analysis.log
```

### 测试组件
```bash
# 测试股票数据
python3 stock_analysis/data_fetchers/stock_data.py

# 测试新闻获取
python3 stock_analysis/data_fetchers/news_fetcher.py

# 测试完整分析
python3 stock_analysis/analyzers/stock_analyzer.py
```

---

## 🎯 热门股票

### A 股
- 600519 - 贵州茅台
- 000858 - 五粮液
- 601318 - 中国平安
- 600036 - 招商银行
- 000001 - 平安银行

### 美股
- AAPL - 苹果
- MSFT - 微软
- GOOGL - 谷歌
- TSLA - 特斯拉
- NVDA - 英伟达

---

## ⚠️ 风险提示

**重要声明：**
1. 本系统仅供参考，不构成投资建议
2. 股市有风险，投资需谨慎
3. 请根据自身情况做出投资决策
4. 建议咨询专业投资顾问

---

## 📚 更多文档

- [STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md) - 完整使用指南
- [README.md](README.md) - 项目主文档
- [MINIPROGRAM_DEPLOY.md](MINIPROGRAM_DEPLOY.md) - 小程序部署

---

**创建时间：** 2026-01-28  
**端口：** 5002  
**状态：** ✅ 可用
