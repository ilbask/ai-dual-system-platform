# 更新日志

## 2026-01-21 - 修复所有依赖和运行问题

### ✅ 已解决的问题

#### 0. Python 版本不一致问题 ⚠️ **重要**
**问题**：
- 系统有多个 Python 版本（3.9 和 3.12）
- 程序运行使用 Python 3.12，但依赖安装到了 Python 3.9

**解决方案**：
```bash
# 在 Python 3.12 上安装所有依赖
/Library/Frameworks/Python.framework/Versions/3.12/bin/python3 -m pip install --user \
  langchain langchain-community langchain-openai python-dotenv requests pandas matplotlib dashscope qianfan
```

或者使用简化命令：
```bash
python3 -m pip install --user dashscope qianfan langchain-openai
```

#### 1. 缺失的依赖包
**问题**：
- 阿里千问初始化失败：缺少 `dashscope` 包
- 文心一言初始化失败：缺少 `qianfan` 包
- ChatOpenAI 废弃警告

**解决方案**：
```bash
pip3 install dashscope qianfan langchain-openai
```

#### 2. 导入语句更新
**修改前**：
```python
from langchain_community.chat_models import ChatOpenAI
```

**修改后**：
```python
from langchain_openai import ChatOpenAI
```

#### 3. 完整依赖列表
所有必需的包：
- `langchain` - LangChain 核心库
- `langchain-community` - 社区扩展（包含各大模型接口）
- `langchain-openai` - OpenAI 兼容接口（用于 DeepSeek）
- `python-dotenv` - 环境变量管理
- `requests` - HTTP 请求
- `pandas` - 数据处理
- `matplotlib` - 数据可视化
- `dashscope` - 阿里千问 SDK
- `qianfan` - 百度文心一言 SDK

### 📝 新增文件

1. **install_dependencies.sh** - 一键安装脚本
   ```bash
   ./install_dependencies.sh
   ```

2. **env_template.txt** - API 密钥配置模板
   ```bash
   cp env_template.txt .env
   ```

3. **README.md** - 完整使用说明

4. **CHANGELOG.md** - 本文件

### 🚀 现在可以运行了！

确保已配置 API 密钥后，直接运行：
```bash
python3 large_model_comparison_agent.py
```

或者：
```bash
./large_model_comparison_agent.py
```

### ⚠️ 注意事项

1. **Redis 警告**：可以忽略，只在分布式环境中需要
2. **OpenSSL 警告**：不影响功能，与系统 LibreSSL 版本相关
3. **PATH 警告**：可选，添加 `/Users/it/Library/Python/3.9/bin` 到 PATH 可使用命令行工具

### ✅ 验证结果

- ✅ Python 语法检查通过
- ✅ 所有依赖成功导入
- ✅ 阿里千问：`Tongyi` 类正确初始化
- ✅ 文心一言：`QianfanLLMEndpoint` 类正确初始化
- ✅ DeepSeek：`ChatOpenAI` 类正确初始化（OpenAI 兼容）
- ✅ 腾讯混元：自定义 API 调用正常
- ✅ 字节豆包：自定义 API 调用正常

### 🎯 测试建议

首次运行前，请确保：
1. 至少配置一个模型的 API 密钥
2. 网络连接正常
3. Python 版本 >= 3.9

如果只想测试某个模型，可以只配置该模型的密钥，其他模型会显示"初始化失败"但不影响程序运行。

