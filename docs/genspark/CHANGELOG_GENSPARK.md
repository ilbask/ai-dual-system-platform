# 更新日志 - Genspark AI 集成

## 版本 2.0.0 - 2026-01-28

### 🌟 重大更新：Genspark AI 集成

#### 新增功能

1. **多 AI 引擎支持**
   - 新增 Genspark AI 引擎（通过 Genspark2API）
   - 支持动态切换阿里千问 / Genspark
   - 新增环境变量 `USE_GENSPARK` 控制引擎选择

2. **多模型支持**
   - OpenAI 系列：GPT-4.1, GPT-5, O1, O3 等
   - Claude 系列：Opus-4, Sonnet-4 等
   - Gemini 系列：2.5 Pro, 2.5 Flash 等
   - DeepSeek 系列：V3, R1
   - Grok 系列：Grok-4

3. **联网搜索功能**
   - 所有模型支持 `-search` 后缀启用联网
   - 实时获取最新旅游信息
   - 适合需要时效性的查询

4. **新增文件**
   - `genspark_integration.py` - Genspark 集成模块
   - `docker-compose.genspark.yml` - Docker 部署配置
   - `docs/GENSPARK_INTEGRATION.md` - 完整集成指南
   - `docs/GENSPARK_QUICK_REF.md` - 快速参考
   - `scripts/test_genspark.sh` - 集成测试脚本

#### 代码变更

1. **`travel_advisor.py`**
   ```python
   # 新增参数支持
   def __init__(self, use_genspark: bool = False, genspark_model: str = "gpt-4.1")
   
   # 新增方法
   def _init_llm(self)  # 替代原 _init_qwen()
   ```

2. **`app.py`**
   - 新增 `USE_GENSPARK` 和 `GENSPARK_MODEL` 环境变量读取
   - 启动时显示当前使用的 AI 引擎

3. **`env_template.txt`**
   - 新增 Genspark 相关环境变量配置
   - 详细的部署说明注释

#### 文档更新

1. **`README.md`**
   - 新增 AI 引擎对比表
   - 新增 Genspark 配置章节
   - 新增支持的模型列表
   - 新增 Genspark 相关故障排查

2. **新增文档**
   - Genspark 完整集成指南（17 章节）
   - Genspark 快速参考（命令速查）

#### 依赖变更

新增依赖：
```
langchain-openai>=0.0.1
```

保持兼容：
```
langchain>=0.1.0
langchain-community>=0.0.10
```

---

## 版本 1.0.0 - 2026-01-20

### 初始版本

- ✅ 阿里千问 AI 集成
- ✅ 5 大旅游平台数据整合
- ✅ Flask Web 应用
- ✅ 响应式 UI 界面
- ✅ 脚本化部署管理

---

## 升级指南

### 从 v1.0.0 升级到 v2.0.0

#### 1. 更新代码

```bash
git pull origin main
```

#### 2. 安装新依赖

```bash
pip3 install langchain-openai
```

#### 3. 更新环境变量

```bash
# 备份原配置
cp .env .env.backup

# 参考新模板更新
cp env_template.txt .env.new
# 手动合并配置
```

#### 4. （可选）部署 Genspark2API

如果想使用 Genspark：

```bash
# 1. 获取 Cookie
# 访问 https://www.genspark.ai，F12 → Network → 复制 session_id

# 2. 部署服务
docker run -d --name genspark2api \
  -p 7055:7055 \
  -e GS_COOKIE="session_id=xxx" \
  -e API_SECRET="your_key" \
  deanxv/genspark2api:latest

# 3. 配置 .env
echo "USE_GENSPARK=true" >> .env
echo "GENSPARK_API_KEY=your_key" >> .env
```

#### 5. 重启服务

```bash
./scripts/deployment/stop_travel_web.sh
./scripts/deployment/start_travel_web_bg.sh
```

#### 6. 验证升级

```bash
# 运行测试
python3 genspark_integration.py

# 或运行完整测试
./scripts/test_genspark.sh
```

---

## 兼容性说明

### 向后兼容

- ✅ 所有 v1.0.0 配置继续有效
- ✅ 默认使用阿里千问（无需修改）
- ✅ 现有 API 接口保持不变
- ✅ Web UI 无变化

### 新特性可选

- Genspark 集成完全可选
- 不影响现有部署
- 可随时启用/禁用

---

## 已知问题

### Genspark Cookie 有效期

**问题**：Genspark 的 session_id 有一定有效期

**影响**：Cookie 过期后 API 调用失败

**解决**：定期更新 Cookie（详见文档）

**状态**：等待 Genspark 官方 API

---

## 路线图

### v2.1.0（计划中）

- [ ] 支持流式输出到 Web 界面
- [ ] 添加模型性能监控
- [ ] 实现模型自动回退机制
- [ ] 优化错误提示信息

### v2.2.0（计划中）

- [ ] 支持用户自定义模型参数
- [ ] 添加对话历史记录
- [ ] 实现多轮对话功能
- [ ] 增强缓存机制

### v3.0.0（未来）

- [ ] 支持更多 AI 提供商
- [ ] 实现真实旅游数据爬取
- [ ] 添加用户评价系统
- [ ] 移动端应用开发

---

## 贡献者

- 主要开发：LLM_integrated Team
- 参考项目：[Genspark2API](https://github.com/deanxv/genspark2api)

---

## 反馈

如有问题或建议，请：
1. 查看文档：`docs/GENSPARK_INTEGRATION.md`
2. 运行测试：`./scripts/test_genspark.sh`
3. 查看日志：`logs/travel_web.log`

---

**最后更新：** 2026-01-28  
**下一版本预计：** 2026-02
