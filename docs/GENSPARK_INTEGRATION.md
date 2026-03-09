# Genspark AI 集成指南

## 📖 概述

本指南介绍如何将 **Genspark AI** 集成到智能旅游推荐系统中。由于 Genspark 目前没有官方公开 API，我们使用社区开源项目 [Genspark2API](https://github.com/deanxv/genspark2api) 作为中间层。

## 🏗️ 架构说明

```
LangChain (旅游推荐系统)
    ↓
ChatOpenAI (兼容接口)
    ↓
Genspark2API (本地/云端服务)
    ↓
Genspark.ai (AI 执行层)
```

## 🚀 快速开始

### 第一步：获取 Genspark Cookie

1. **访问 Genspark 并登录**
   - 打开 https://www.genspark.ai
   - 完成账号登录

2. **打开开发者工具**
   - Windows/Linux: 按 `F12`
   - Mac: 按 `Command + Option + I`

3. **获取 Cookie**
   - 切换到 **Network（网络）** 标签
   - 在 Genspark 页面发送任意问题
   - 找到请求头中的 `Cookie` 字段
   - 复制 `session_id=xxxxx` 部分

   示例：
   ```
   session_id=f9c60xxxxxxcb6d
   ```

### 第二步：部署 Genspark2API

#### 方式 A：Docker 命令（推荐）

```bash
docker run -d --name genspark2api \
  -p 7055:7055 \
  -v $(pwd)/data/genspark:/app/genspark2api/data \
  -e GS_COOKIE="session_id=你的cookie值" \
  -e API_SECRET="your_api_secret_key" \
  -e TZ=Asia/Shanghai \
  deanxv/genspark2api:latest
```

#### 方式 B：Docker Compose

1. 编辑 `docker-compose.genspark.yml`：

```yaml
# 修改以下两个环境变量
- GS_COOKIE=session_id=你的cookie值
- API_SECRET=your_api_secret_key
```

2. 启动服务：

```bash
docker-compose -f docker-compose.genspark.yml up -d
```

#### 方式 C：云端部署（Zeabur）

1. Fork [GitHub 仓库](https://github.com/deanxv/genspark2api)
2. 登录 [Zeabur](https://zeabur.com) 并关联 GitHub
3. 配置环境变量：
   - `GS_COOKIE`: session_id=xxxxx
   - `API_SECRET`: your_api_secret_key
4. 一键部署

#### 验证服务

访问 `http://localhost:7055` 确认服务正常运行。

### 第三步：配置环境变量

1. 复制环境变量模板：

```bash
cp env_template.txt .env
```

2. 编辑 `.env` 文件：

```bash
# 启用 Genspark
USE_GENSPARK=true

# Genspark API 配置（与 Docker 的 API_SECRET 一致）
GENSPARK_API_KEY=your_api_secret_key
GENSPARK_BASE_URL=http://localhost:7055/v1

# 选择模型（可选）
GENSPARK_MODEL=gpt-4.1
```

### 第四步：安装依赖

```bash
pip install langchain langchain-openai
```

### 第五步：启动服务

```bash
# 启动 Web 服务（前台运行）
./scripts/deployment/start_travel_web.sh

# 或后台运行
./scripts/deployment/start_travel_web_bg.sh
```

访问 `http://localhost:5001` 使用旅游推荐系统。

## 🎯 支持的模型

Genspark2API 支持多种先进的 AI 模型：

### OpenAI 系列
- `gpt-4.1` - GPT-4.1（推荐）
- `gpt-5` - GPT-5
- `gpt-5-pro` - GPT-5 Pro
- `o1` - O1
- `o3` - O3
- `o3-pro` - O3 Pro

### Claude 系列
- `claude-opus-4` - Claude Opus 4
- `claude-sonnet-4` - Claude Sonnet 4
- `claude-sonnet-4-5` - Claude Sonnet 4.5
- `claude-3-7-sonnet` - Claude 3.7 Sonnet

### Gemini 系列
- `gemini-2.5-pro` - Gemini 2.5 Pro
- `gemini-2.5-flash` - Gemini 2.5 Flash
- `gemini-2.0-flash` - Gemini 2.0 Flash

### DeepSeek 系列
- `deep-seek-v3` - DeepSeek V3
- `deep-seek-r1` - DeepSeek R1

### Grok 系列
- `grok-4-0709` - Grok 4

### 联网搜索模式

在任意模型名称后追加 `-search` 后缀启用联网搜索：
- `gpt-4.1-search`
- `claude-sonnet-4-search`
- `gemini-2.5-pro-search`

## 🧪 测试集成

运行测试脚本验证配置：

```bash
python genspark_integration.py
```

测试包括：
- 基本对话测试（GPT-4.1）
- Claude 模型测试
- 联网搜索测试（Gemini + Search）
- 流式输出测试

## 📝 使用示例

### 示例 1：基本对话

```python
from genspark_integration import GensparkLLM

llm = GensparkLLM(model="gpt-4.1")
response = llm.invoke("推荐北京三日游")
print(response)
```

### 示例 2：使用系统消息

```python
llm = GensparkLLM(model="claude-sonnet-4")
response = llm.invoke(
    "推荐适合老人的旅游目的地",
    system_message="你是专业的旅游顾问，擅长为不同人群提供个性化建议"
)
print(response)
```

### 示例 3：联网搜索

```python
llm = GensparkLLM(model="gemini-2.5-pro-search")
response = llm.invoke("2026年春节期间哪些城市最值得去？")
print(response)
```

### 示例 4：流式输出

```python
llm = GensparkLLM(model="gpt-4.1", streaming=True)
for chunk in llm.stream("写一份详细的云南七日游攻略"):
    print(chunk, end="", flush=True)
```

## ⚙️ 环境变量说明

### 应用级配置

| 变量名 | 必填 | 说明 | 默认值 |
|--------|------|------|--------|
| `USE_GENSPARK` | 否 | 是否使用 Genspark（true/false） | false |
| `GENSPARK_MODEL` | 否 | Genspark 模型名称 | gpt-4.1 |
| `GENSPARK_API_KEY` | 是* | API 密钥（与 API_SECRET 一致） | - |
| `GENSPARK_BASE_URL` | 否 | API 基础地址 | http://localhost:7055/v1 |
| `DASHSCOPE_API_KEY` | 是* | 阿里千问 API Key（备用） | - |

\* `GENSPARK_API_KEY` 和 `DASHSCOPE_API_KEY` 至少需要配置一个

### Genspark2API 服务配置

| 变量名 | 必填 | 说明 | 默认值 |
|--------|------|------|--------|
| `GS_COOKIE` | ✅ 必填 | Genspark Cookie（session_id=...） | - |
| `API_SECRET` | ✅ 必填 | 自定义 API 密钥 | - |
| `PROXY_URL` | 可选 | 网络代理地址 | - |
| `AUTO_DEL_CHAT` | 可选 | 自动删除对话（0=不删，1=删） | 0 |
| `REASONING_HIDE` | 可选 | 隐藏推理过程（0=显示，1=隐藏） | 0 |
| `REQUEST_RATE_LIMIT` | 可选 | IP 请求频率限制（次/分钟） | 60 |

## ⚠️ 注意事项

### Cookie 有效期

Genspark 的 `session_id` 有一定有效期。登录失效后需要：
1. 重新获取 Cookie
2. 更新 `docker-compose.genspark.yml` 中的 `GS_COOKIE`
3. 重启 Genspark2API 服务：
   ```bash
   docker-compose -f docker-compose.genspark.yml restart
   ```

### 使用条款

- Genspark2API 属于非官方逆向工程方案
- 使用时请遵守 Genspark 用户使用条款（ToS）
- 避免高频批量请求导致账号受限

### 官方 API 期待中

社区正在等待 Genspark 发布官方 API。一旦发布，可直接使用官方 Key，无需 Genspark2API 中间层。

## 🔍 故障排查

### 问题 1：连接失败

**错误信息：**
```
Genspark API 调用失败: Connection refused
```

**解决方案：**
1. 确认 Genspark2API 服务正在运行：
   ```bash
   docker ps | grep genspark2api
   ```
2. 检查端口是否被占用：
   ```bash
   lsof -i :7055
   ```
3. 查看服务日志：
   ```bash
   docker logs genspark2api
   ```

### 问题 2：Cookie 失效

**错误信息：**
```
401 Unauthorized
```

**解决方案：**
1. 重新获取 Genspark Cookie
2. 更新 Docker 环境变量
3. 重启服务

### 问题 3：模型不可用

**错误信息：**
```
Model not found
```

**解决方案：**
1. 检查模型名称拼写
2. 参考支持的模型列表
3. 使用默认模型 `gpt-4.1` 测试

## 🔗 参考资源

- [Genspark2API GitHub 仓库](https://github.com/deanxv/genspark2api)
- [LangChain ChatOpenAI 文档](https://python.langchain.com/docs/integrations/chat/openai/)
- [Genspark 官方网站](https://www.genspark.ai)
- [Docker 安装指南](https://docs.docker.com/get-docker/)

## 🤝 切换回阿里千问

如需切换回阿里千问，只需修改 `.env`：

```bash
# 禁用 Genspark
USE_GENSPARK=false

# 确保配置了阿里千问
DASHSCOPE_API_KEY=your_dashscope_api_key
```

重启服务即可。

## 📊 性能对比

| AI 引擎 | 优势 | 适用场景 |
|---------|------|----------|
| **Genspark** | 多模型选择、联网搜索、最新信息 | 需要实时数据、探索性查询 |
| **阿里千问** | 稳定、官方支持、中文优化 | 日常对话、离线场景 |

---

**更新时间：** 2026-01-28  
**版本：** v1.0  
**作者：** LLM_integrated Team
