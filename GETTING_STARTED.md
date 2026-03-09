# 🚀 开始使用 - AI 双系统平台

## 👋 欢迎

欢迎使用 **AI 双系统平台**！本平台包含两个强大的 AI 系统：

- 🌏 **智能旅游推荐系统** - 多平台旅游数据整合 + AI 智能分析
- 📈 **智能股票分析系统** - 实时数据监控 + 新闻分析 + AI 预测

---

## ⚡ 5 分钟快速开始

### 第 1 步：安装依赖（2 分钟）

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated

# 安装旅游系统依赖
pip3 install -r requirements_cache.txt

# 安装股票系统依赖
pip3 install -r requirements_stock.txt
```

### 第 2 步：配置 API Key（1 分钟）

```bash
# 复制模板
cp env_template.txt .env

# 编辑 .env 文件
nano .env
```

**设置阿里千问 API Key：**
```bash
DASHSCOPE_API_KEY=sk-your-api-key-here
```

> 💡 获取 API Key：访问 [阿里云百炼平台](https://dashscope.console.aliyun.com/)

### 第 3 步：启动服务（1 分钟）

```bash
# 启动所有服务
./scripts/start_all_services.sh
```

### 第 4 步：访问应用（1 分钟）

打开浏览器：

- **旅游推荐**：http://localhost:5001
- **股票分析**：http://localhost:5002

---

## 🎯 使用示例

### 🌏 旅游推荐

#### Web 版本

1. 打开 http://localhost:5001
2. 输入查询，例如：
   ```
   北京3天2夜，预算2000元，喜欢历史文化
   ```
3. 点击"获取建议"
4. 查看多平台推荐结果
5. 可选：点击"生成网页"下载 HTML

#### 小程序版本

1. 打开微信开发者工具
2. 导入项目：`miniprogram/` 目录
3. 选择测试号
4. 在"旅游"标签页输入查询
5. 查看推荐结果

### 📈 股票分析

#### Web 版本

1. 打开 http://localhost:5002
2. 输入股票代码，例如：
   ```
   股票代码：600519
   股票名称：贵州茅台
   ```
3. 点击"开始分析"
4. 查看：
   - 实时行情
   - 交易建议
   - 相关新闻
   - AI 分析

#### 小程序版本

1. 在微信开发者工具中
2. 切换到"股票"标签页
3. 输入股票代码
4. 查看分析结果

---

## 📚 学习路径

### 新手路径（推荐）

```
1. 阅读 README.md（10 分钟）
   ↓
2. 快速开始（5 分钟）
   ↓
3. 体验旅游推荐（5 分钟）
   ↓
4. 体验股票分析（5 分钟）
   ↓
5. 阅读完整指南（30 分钟）
```

### 进阶路径

```
1. 阅读 FEATURES_OVERVIEW.md
   ↓
2. 阅读 API_REFERENCE.md
   ↓
3. 阅读 DEPLOYMENT_GUIDE.md
   ↓
4. 自定义扩展
```

---

## 📖 文档导航

### 快速开始
- [README.md](README.md) - 项目主文档 ⭐
- [STOCK_QUICKSTART.md](STOCK_QUICKSTART.md) - 股票快速开始
- [GETTING_STARTED.md](GETTING_STARTED.md) - 本文档

### 完整指南
- [DOCUMENTATION.md](DOCUMENTATION.md) - 旅游系统完整文档
- [STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md) - 股票系统完整指南

### 部署文档
- [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) - 通用部署指南
- [MINIPROGRAM_DEPLOY.md](MINIPROGRAM_DEPLOY.md) - 小程序部署

### 功能文档
- [FEATURES_OVERVIEW.md](FEATURES_OVERVIEW.md) - 功能总览
- [API_REFERENCE.md](API_REFERENCE.md) - API 接口文档
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - 项目总结
- [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - 项目结构

---

## 🔧 常用命令

### 启动服务

```bash
# 启动所有服务
./scripts/start_all_services.sh

# 启动单个服务
./scripts/deployment/start_travel_web_bg.sh  # 旅游系统
./scripts/start_stock_analysis.sh            # 股票系统
```

### 停止服务

```bash
# 停止所有服务
./scripts/stop_all_services.sh

# 停止单个服务
./scripts/deployment/stop_travel_web.sh      # 旅游系统
./scripts/stop_stock_analysis.sh             # 股票系统
```

### 查看日志

```bash
# 实时查看
tail -f logs/travel_web.log
tail -f logs/stock_analysis.log

# 查看最近 100 行
tail -n 100 logs/travel_web.log
```

### 测试组件

```bash
# 旅游系统
python3 travel_advisor.py
python3 cache_manager.py

# 股票系统
python3 stock_analysis/data_fetchers/stock_data.py
python3 stock_analysis/analyzers/stock_analyzer.py
```

---

## 🎨 功能演示

### 旅游推荐示例

**输入：**
```
云南7天深度游，预算5000元，喜欢自然风光和民族文化
```

**输出：**
- ✅ 总体推荐：行程概览、预算分配
- ✅ 小红书：网红打卡地、美食推荐
- ✅ 马蜂窝：深度游记、攻略
- ✅ 携程：酒店、机票、景点门票
- ✅ 去哪儿：性价比对比
- ✅ 驴妈妈：周边游、特色体验
- ✅ HTML 网页：精美的行程网页

### 股票分析示例

**输入：**
```
股票代码：600519
股票名称：贵州茅台
```

**输出：**
- ✅ 实时行情：价格、涨跌幅、成交量
- ✅ 技术指标：MA、RSI、MACD、KDJ
- ✅ 相关新闻：公司公告、机构观点
- ✅ 财经要闻：宏观政策、市场动态
- ✅ 宏观指标：GDP、CPI、利率
- ✅ AI 分析：技术面、基本面、资金面
- ✅ 交易建议：买入/观望/谨慎，止损止盈

---

## 🎯 使用技巧

### 旅游推荐

1. **详细描述** - 包含目的地、天数、预算、偏好
2. **使用示例** - 参考页面上的示例查询
3. **利用缓存** - 相似查询会快速返回
4. **生成网页** - 保存精美的行程网页

### 股票分析

1. **热门股票** - 点击热门股票快速分析
2. **完整信息** - 输入股票名称获得更准确的分析
3. **关注建议** - 重点关注交易建议和止损止盈价
4. **风险控制** - 严格遵守止损纪律

---

## ⚠️ 注意事项

### 旅游推荐系统
- 推荐信息仅供参考
- 实际出行请以官方信息为准
- 注意安全，理性消费

### 股票分析系统
- **本系统仅供参考，不构成投资建议**
- **股市有风险，投资需谨慎**
- **请根据自身情况做出投资决策**
- **建议咨询专业投资顾问**

---

## 🐛 常见问题

### Q1: 服务启动失败

**A:** 
```bash
# 检查端口是否被占用
lsof -i :5001
lsof -i :5002

# 停止占用进程
kill -9 <PID>

# 重新启动
./scripts/start_all_services.sh
```

### Q2: 依赖安装失败

**A:** 
```bash
# 升级 pip
python3 -m pip install --upgrade pip

# 使用国内镜像
pip3 install -r requirements_stock.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q3: AI 调用失败

**A:** 
1. 检查 `.env` 中的 `DASHSCOPE_API_KEY`
2. 检查网络连接
3. 查看日志：`tail -f logs/*.log`

### Q4: 小程序无法连接

**A:** 
1. 确认后端服务已启动（端口 5001）
2. 在开发者工具中勾选"不校验合法域名"
3. 检查 `app.js` 中的 `apiBase` 配置

### Q5: 缓存不生效

**A:** 
```bash
# 检查 .env 配置
ENABLE_CACHE=true

# 查看缓存统计
curl http://localhost:5001/api/cache/stats
```

---

## 🎉 开始探索

### 推荐顺序

1. **先体验旅游推荐**
   - 功能更成熟
   - 响应速度快（有缓存）
   - 结果更丰富

2. **再体验股票分析**
   - 了解 AI 分析能力
   - 学习股票分析方法
   - 注意风险提示

3. **尝试小程序版本**
   - 体验移动端
   - 测试两个系统
   - 查看历史记录

---

## 📞 获取帮助

### 文档
- 查看 [README.md](README.md)
- 查看 [FEATURES_OVERVIEW.md](FEATURES_OVERVIEW.md)
- 查看 [API_REFERENCE.md](API_REFERENCE.md)

### 测试
```bash
# 测试旅游系统
python3 travel_advisor.py

# 测试股票系统
python3 stock_analysis/analyzers/stock_analyzer.py
```

### 日志
```bash
# 查看日志
tail -f logs/travel_web.log
tail -f logs/stock_analysis.log
```

---

## 🎯 下一步

### 学习更多
- 阅读 [STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md)
- 阅读 [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
- 探索 [docs/](docs/) 目录

### 自定义扩展
- 添加更多数据源
- 自定义分析规则
- 扩展功能模块

### 生产部署
- 配置 Nginx
- 设置 HTTPS
- 部署到服务器
- 发布小程序

---

**祝您使用愉快！**

**创建时间：** 2026-01-28  
**版本：** v2.0.0  
**状态：** ✅ 完整可用
