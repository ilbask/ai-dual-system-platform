# 多大模型对比智能体

基于 LangChain 的多大模型调用和对比工具，支持同时调用多个国内主流大语言模型并进行对比评分。

## 支持的模型

- ✅ **阿里千问**（通义千问）
- ✅ **DeepSeek**

## 功能特性

1. **统一调用接口**：一次调用所有配置好的大模型
2. **多维度评分**：支持准确性、逻辑性、丰富度、速度、流畅性五个维度的人工评分
3. **可视化对比**：自动生成对比图表并保存
4. **性能统计**：记录每个模型的响应时间

## 安装依赖

```bash
pip3 install langchain langchain-community langchain-openai python-dotenv requests pandas matplotlib dashscope
```

说明：
- `langchain` `langchain-community` `langchain-openai`: LangChain 核心库
- `python-dotenv`: 环境变量管理
- `requests` `pandas` `matplotlib`: 数据处理和可视化
- `dashscope`: 阿里千问（通义千问）SDK

## 配置 API 密钥

1. 复制配置模板：
```bash
cp env_template.txt .env
```

2. 编辑 `.env` 文件，填入你的 API 密钥：
```bash
# 阿里通义千问
DASHSCOPE_API_KEY=sk-xxxxx

# DeepSeek
DEEPSEEK_API_KEY=sk-xxxxx
```

## 使用方法

### 方法1：使用启动脚本（推荐）⭐
```bash
# 前台运行（适合交互式评分）
./start.sh

# 后台运行（适合长时间运行）
./start_background.sh

# 查看运行状态
./status.sh

# 停止程序
./stop.sh
```

**启动脚本功能：**
- ✅ 自动检测并终止已有进程
- ✅ 重新启动新进程
- ✅ 记录日志到 `llm_agent.log`
- ✅ 进程管理（PID 文件）

### 方法2：直接执行
```bash
./large_model_comparison_agent.py
```

### 方法3：使用 Python 运行
```bash
python3 large_model_comparison_agent.py
```

## 运行流程

1. 程序会依次调用所有配置好的模型
2. 每个模型返回结果后会显示响应时间
3. 所有模型调用完成后，会进入交互式评分环节
4. 为每个模型的每个维度打分（0-10分）
5. 自动生成评分表格和可视化图表
6. 图表保存为 `llm_comparison_result.png`

## 自定义测试

修改代码中的测试 Prompt：

```python
test_prompt = "你的测试问题"
```

## 注意事项

1. 需要先获取各平台的 API 密钥
2. 某些模型可能需要付费或有调用限制
3. 首次运行可能需要下载模型依赖（较慢）
4. 如果某个模型未配置或调用失败，会显示错误信息但不影响其他模型运行

## 代码修复说明

已修复的问题：
- ✅ 添加 Python shebang 行（`#!/usr/bin/env python3`）
- ✅ 修复导入语句（`DashScope` → `Tongyi`）
- ✅ 修复 DeepSeek 接口（使用 `ChatOpenAI` 兼容模式）
- ✅ 修复百度千帆参数（`api_key` → `qianfan_ak`）
- ✅ 添加执行权限
- ✅ 完善错误处理

## 版本信息

- Python: 3.9+
- LangChain: 0.3.27
- LangChain-Community: 0.3.31

## 许可证

MIT License

