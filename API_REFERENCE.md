# 📡 API 接口文档

## 基础信息

### 服务地址

| 服务 | 地址 | 端口 |
|-----|------|-----|
| 旅游推荐 | http://localhost:5001 | 5001 |
| 股票分析 | http://localhost:5002 | 5002 |
| 小程序统一后端 | http://localhost:5001 | 5001 |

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

---

## 🌏 旅游推荐 API

### Base URL
```
http://localhost:5001/api
```

### 1. 获取旅游建议

```
POST /api/advice
```

**请求：**
```json
{
  "query": "北京3天2夜，预算2000元"
}
```

**响应：**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "query": "北京3天2夜，预算2000元",
    "optimized_prompt": "优化后的提示词...",
    "overall_recommendation": "总体推荐...",
    "platform_recommendations": {
      "xiaohongshu": "小红书推荐...",
      "mafengwo": "马蜂窝推荐...",
      "ctrip": "携程推荐...",
      "qunar": "去哪儿推荐...",
      "lvmama": "驴妈妈推荐..."
    },
    "cache_hit": false,
    "response_time": 12.5
  }
}
```

### 2. 生成 HTML 网页

```
POST /api/advice/html
```

**请求：**
```json
{
  "query": "云南7天深度游"
}
```

**响应：**
```json
{
  "code": 200,
  "data": {
    "html": "<html>...</html>",
    "query": "云南7天深度游"
  }
}
```

### 3. 获取示例查询

```
GET /api/examples
```

**响应：**
```json
{
  "code": 200,
  "data": [
    "北京3天2夜，预算2000元",
    "云南7天深度游，预算5000元",
    ...
  ]
}
```

### 4. 获取 AI 信息

```
GET /api/ai-info
```

**响应：**
```json
{
  "code": 200,
  "data": {
    "engine": "tongyi",
    "model": "qwen-turbo",
    "features": ["多平台推荐", "智能分析"]
  }
}
```

### 5. 缓存统计

```
GET /api/cache/stats
```

**响应：**
```json
{
  "code": 200,
  "data": {
    "enabled": true,
    "layer1_size": 15,
    "layer2_size": 20,
    "total_queries": 50,
    "cache_hits": 30,
    "hit_rate": "60.0%"
  }
}
```

### 6. 清除缓存

```
POST /api/cache/clear
```

**响应：**
```json
{
  "code": 200,
  "message": "缓存已清除"
}
```

---

## 📈 股票分析 API

### Base URL（独立服务）
```
http://localhost:5002/api
```

### Base URL（小程序统一后端）
```
http://localhost:5001/api
```

### 1. 分析股票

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
      "open_price": 1640.00,
      "close_price": 1630.00,
      "high_price": 1660.00,
      "low_price": 1635.00,
      "volume": 5000000,
      "amount": 8250000000,
      "change": 20.50,
      "change_percent": 2.35,
      "timestamp": "2026-01-28T10:00:00",
      "market": "A股"
    },
    "technical_indicators": {
      "ma5": 1640.0,
      "ma10": 1635.0,
      "ma20": 1630.0,
      "ma60": 1625.0,
      "rsi": 65.5,
      "macd": 0.5,
      "kdj_k": 70.0,
      "kdj_d": 65.0,
      "kdj_j": 75.0,
      "volume_ratio": 1.2,
      "turnover_rate": 2.5
    },
    "stock_news": [
      {
        "title": "贵州茅台发布年度业绩预告，净利润同比增长30%",
        "source": "证券时报",
        "time": "1小时前",
        "category": "公司公告",
        "sentiment": "positive"
      }
    ],
    "financial_news": [
      {
        "title": "央行宣布降准0.5个百分点",
        "source": "新华社",
        "time": "2小时前",
        "category": "宏观经济",
        "sentiment": "positive"
      }
    ],
    "macro_indicators": {
      "domestic": {
        "gdp_growth": 5.2,
        "cpi": -0.3,
        "pmi": 49.0
      },
      "international": {
        "us_gdp_growth": 2.5,
        "us_interest_rate": 5.5,
        "gold": 2100.0
      }
    },
    "ai_analysis": "AI 分析内容...",
    "trading_suggestion": {
      "action": "买入",
      "confidence": "较高",
      "score": 3.5,
      "reasons": [
        "RSI 超卖，可能反弹",
        "MACD 金叉，趋势向好",
        "价格站上短期均线"
      ],
      "color": "success",
      "stop_loss": 1567.98,
      "take_profit": 1815.55,
      "position_suggestion": "建议仓位不超过30%"
    },
    "analysis_time": "2026-01-28T10:00:00"
  }
}
```

### 2. 获取实时数据

```
GET /api/stock/realtime/{stock_code}
```

**示例：**
```
GET /api/stock/realtime/600519
```

**响应：**
```json
{
  "code": 200,
  "data": {
    "code": "600519",
    "name": "贵州茅台",
    "current_price": 1650.50,
    "change_percent": 2.35,
    "volume": 5000000,
    "amount": 8250000000
  }
}
```

### 3. 获取财经新闻

```
GET /api/stock/news?limit=10
```

**参数：**
- `limit` - 新闻数量（默认 10）

**响应：**
```json
{
  "code": 200,
  "data": [
    {
      "title": "央行宣布降准0.5个百分点",
      "source": "新华社",
      "time": "2小时前",
      "category": "宏观经济",
      "sentiment": "positive",
      "summary": "中国人民银行决定..."
    }
  ]
}
```

### 4. 获取宏观指标

```
GET /api/stock/macro
```

**响应：**
```json
{
  "code": 200,
  "data": {
    "domestic": {
      "gdp_growth": 5.2,
      "cpi": -0.3,
      "ppi": -2.7,
      "pmi": 49.0
    },
    "international": {
      "us_gdp_growth": 2.5,
      "us_interest_rate": 5.5,
      "gold": 2100.0
    }
  }
}
```

### 5. 获取热门股票

```
GET /api/stock/popular
```

**响应：**
```json
{
  "code": 200,
  "data": [
    {"code": "600519", "name": "贵州茅台", "market": "A股"},
    {"code": "AAPL", "name": "苹果", "market": "美股"}
  ]
}
```

---

## 🔧 错误码

| 错误码 | 说明 | 处理方式 |
|-------|------|---------|
| 200 | 成功 | - |
| 400 | 请求参数错误 | 检查请求参数 |
| 404 | 接口不存在 | 检查 URL 路径 |
| 500 | 服务器内部错误 | 查看日志，联系技术支持 |

---

## 📊 请求示例

### cURL

#### 旅游推荐

```bash
curl -X POST http://localhost:5001/api/advice \
  -H "Content-Type: application/json" \
  -d '{"query": "北京3天2夜，预算2000元"}'
```

#### 股票分析

```bash
curl -X POST http://localhost:5001/api/stock/analyze \
  -H "Content-Type: application/json" \
  -d '{"stock_code": "600519", "stock_name": "贵州茅台"}'
```

### JavaScript（小程序）

#### 旅游推荐

```javascript
wx.request({
  url: 'http://localhost:5001/api/advice',
  method: 'POST',
  data: {
    query: '北京3天2夜，预算2000元'
  },
  success: (res) => {
    if (res.data.code === 200) {
      console.log(res.data.data)
    }
  }
})
```

#### 股票分析

```javascript
wx.request({
  url: 'http://localhost:5001/api/stock/analyze',
  method: 'POST',
  data: {
    stock_code: '600519',
    stock_name: '贵州茅台'
  },
  success: (res) => {
    if (res.data.code === 200) {
      console.log(res.data.data)
    }
  }
})
```

### Python

#### 旅游推荐

```python
import requests

response = requests.post(
    'http://localhost:5001/api/advice',
    json={'query': '北京3天2夜，预算2000元'}
)

result = response.json()
print(result['data'])
```

#### 股票分析

```python
import requests

response = requests.post(
    'http://localhost:5001/api/stock/analyze',
    json={
        'stock_code': '600519',
        'stock_name': '贵州茅台'
    }
)

result = response.json()
print(result['data'])
```

---

## 🎯 API 使用建议

### 1. 超时设置

- **旅游推荐**：建议 30-60 秒
- **股票分析**：建议 60 秒

### 2. 错误处理

```javascript
wx.request({
  url: apiUrl,
  method: 'POST',
  data: requestData,
  timeout: 60000,
  success: (res) => {
    if (res.data.code === 200) {
      // 处理成功
    } else {
      // 处理业务错误
      wx.showToast({
        title: res.data.message,
        icon: 'none'
      })
    }
  },
  fail: (err) => {
    // 处理网络错误
    wx.showToast({
      title: '网络请求失败',
      icon: 'none'
    })
  }
})
```

### 3. 缓存利用

对于旅游推荐，相似的查询会命中缓存，响应时间 < 1 秒。

### 4. 并发限制

建议单个客户端并发请求不超过 3 个。

---

## 📞 技术支持

### 相关文档
- [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) - 部署指南
- [STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md) - 股票系统指南
- [README.md](README.md) - 项目主文档

### 测试工具
- Postman
- cURL
- 微信开发者工具

---

**更新时间：** 2026-01-28  
**版本：** v2.0.0  
**状态：** ✅ 完整
