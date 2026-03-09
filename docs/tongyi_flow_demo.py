#!/usr/bin/env python3
"""
Tongyi.py 调用流程可视化演示
展示 LangChain Tongyi 类的核心调用流程
"""

def print_flow_diagram():
    """打印调用流程图"""
    
    print("=" * 80)
    print("📊 LangChain Tongyi 调用流程可视化")
    print("=" * 80)
    print()
    
    # 场景1：普通调用
    print("🔹 场景1：普通调用（非流式）")
    print("─" * 80)
    print("""
用户代码:
    llm = Tongyi(dashscope_api_key="sk-xxx")
    result = llm("你好，介绍一下自己")

执行流程:
    
    ┌─────────────────────────────────────┐
    │  1. 用户调用 llm("你好")             │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  2. __call__() 方法                  │
    │     (继承自 BaseLLM)                 │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  3. _generate(prompts=["你好"])      │
    │     - 检查 streaming 标志            │
    │     - streaming=False → 非流式模式   │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  4. _invocation_params()             │
    │     - 准备 API 参数                  │
    │     - 合并默认参数和用户参数         │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  5. generate_with_retry()            │
    │     - 应用重试装饰器                 │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  6. llm.client.call()                │
    │     (dashscope.Generation.call)      │
    │     - 调用阿里云 API                 │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  7. 重试机制监控                     │
    │     - 成功 → 继续                    │
    │     - HTTPError → 重试（最多10次）   │
    │     - ValueError → 不重试，直接抛出  │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  8. check_response(resp)             │
    │     - 检查 status_code               │
    │     - 200 → 成功                     │
    │     - 400/401 → ValueError           │
    │     - 其他 → HTTPError               │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  9. _generation_from_qwen_resp()     │
    │     - 解析响应 JSON                  │
    │     - 提取 text, finish_reason 等    │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  10. 构造 Generation 对象            │
    │      - text: "你好！我是通义千问..." │
    │      - generation_info: {...}        │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  11. 返回 LLMResult                  │
    │      - generations: [[Generation]]   │
    │      - llm_output: {model_name: ...} │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  12. 用户获得结果                    │
    │      result = "你好！我是通义千问..." │
    └─────────────────────────────────────┘
    """)
    
    print()
    print("─" * 80)
    print()
    
    # 场景2：流式调用
    print("🔹 场景2：流式调用")
    print("─" * 80)
    print("""
用户代码:
    llm = Tongyi(streaming=True)
    for chunk in llm.stream("写一首诗"):
        print(chunk, end="", flush=True)

执行流程:
    
    ┌─────────────────────────────────────┐
    │  1. 用户调用 llm.stream("写一首诗")  │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  2. _stream(prompt="写一首诗")       │
    │     - stream=True                    │
    │     - incremental_output=True        │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  3. stream_generate_with_retry()     │
    │     - 应用重试装饰器                 │
    │     - 返回生成器                     │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  4. llm.client.call(stream=True)     │
    │     - 返回流式响应生成器             │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  5. 逐个处理 chunk                   │
    │     for resp in responses:           │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  6. check_response(resp)             │
    │     - 验证每个 chunk                 │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  7. 转换为 GenerationChunk           │
    │     - text: "春" (第1个token)        │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  8. 触发回调                         │
    │     run_manager.on_llm_new_token()   │
    │     - 实时日志、监控等               │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  9. yield chunk 给用户               │
    │     - 用户立即获得 "春"              │
    └──────────────┬──────────────────────┘
                   │
                   ▼ (循环)
    ┌─────────────────────────────────────┐
    │  10. 继续下一个 chunk                │
    │      "眠" → "不" → "觉" → "晓" ...   │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  11. 所有 chunk 完成                 │
    │      finish_reason = "stop"          │
    └─────────────────────────────────────┘
    """)
    
    print()
    print("─" * 80)
    print()
    
    # 场景3：异步调用
    print("🔹 场景3：异步调用")
    print("─" * 80)
    print("""
用户代码:
    async def main():
        llm = Tongyi()
        result = await llm.agenerate(["你好"])

执行流程:
    
    ┌─────────────────────────────────────┐
    │  1. 用户 await llm.agenerate(["你好"])│
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  2. _agenerate(prompts=["你好"])     │
    │     - 检查 streaming 标志            │
    │     - streaming=False → 非流式       │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  3. asyncio.get_running_loop()       │
    │     .run_in_executor()               │
    │     - 获取当前事件循环               │
    │     - 在线程池中执行                 │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  4. functools.partial()              │
    │     generate_with_retry(...)         │
    │     - 在独立线程中执行               │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  5. 同步的 generate_with_retry()     │
    │     - 阻塞的 SDK 调用                │
    │     - 但不阻塞事件循环               │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  6. await 等待结果                   │
    │     - 事件循环继续处理其他任务       │
    │     - 线程完成后返回                 │
    └──────────────┬──────────────────────┘
                   │
                   ▼
    ┌─────────────────────────────────────┐
    │  7. 返回 LLMResult                   │
    │     - 与同步版本相同的结果           │
    └─────────────────────────────────────┘
    """)
    
    print()
    print("=" * 80)
    print()

def print_retry_mechanism():
    """打印重试机制详解"""
    
    print("=" * 80)
    print("🔄 重试机制详解")
    print("=" * 80)
    print()
    
    print("""
重试装饰器配置:
    
    @retry(
        reraise=True,                    # 最终失败时重新抛出异常
        stop=stop_after_attempt(10),     # 最多重试 10 次
        wait=wait_exponential(           # 指数退避策略
            multiplier=1, 
            min=1,                       # 最小等待 1 秒
            max=4                        # 最大等待 4 秒
        ),
        retry=(retry_if_exception_type(HTTPError)),  # 只重试 HTTP 错误
        before_sleep=before_sleep_log(logger, logging.WARNING),
    )

等待时间计算:
    第1次重试: 2^1 * 1 = 2秒
    第2次重试: 2^2 * 1 = 4秒 (达到上限)
    第3次重试: 4秒
    第4次重试: 4秒
    ...

错误分类:
    ┌──────────────────┬─────────────┬──────────────┐
    │  HTTP 状态码     │  错误类型   │  是否重试    │
    ├──────────────────┼─────────────┼──────────────┤
    │  200             │  成功       │  -           │
    │  400 (参数错误)  │  ValueError │  ❌ 不重试   │
    │  401 (认证失败)  │  ValueError │  ❌ 不重试   │
    │  429 (限流)      │  HTTPError  │  ✅ 重试     │
    │  500 (服务器错误)│  HTTPError  │  ✅ 重试     │
    │  502 (网关错误)  │  HTTPError  │  ✅ 重试     │
    │  503 (服务不可用)│  HTTPError  │  ✅ 重试     │
    └──────────────────┴─────────────┴──────────────┘

重试示例:
    
    时间线:
    ────────────────────────────────────────────────────────────
    t=0s    第1次调用 → HTTPError 503 (服务不可用)
    t=2s    第2次调用 → HTTPError 502 (网关错误)
    t=6s    第3次调用 → HTTPError 500 (内部错误)
    t=10s   第4次调用 → 成功 200 ✅
    ────────────────────────────────────────────────────────────
    
    日志输出:
    [WARNING] Retrying in 2 seconds... (attempt 1/10)
    [WARNING] Retrying in 4 seconds... (attempt 2/10)
    [WARNING] Retrying in 4 seconds... (attempt 3/10)
    [INFO] Success after 3 retries
    """)
    
    print()
    print("=" * 80)
    print()

def print_class_structure():
    """打印类结构"""
    
    print("=" * 80)
    print("📦 Tongyi 类结构")
    print("=" * 80)
    print()
    
    print("""
继承关系:
    
    BaseLLM (langchain_core)
        │
        ├─ 抽象方法:
        │   ├─ _generate(prompts, stop, **kwargs) → LLMResult
        │   ├─ _agenerate(...) → LLMResult (可选)
        │   ├─ _stream(...) → Iterator[GenerationChunk] (可选)
        │   └─ _astream(...) → AsyncIterator[GenerationChunk] (可选)
        │
        ├─ 已实现方法:
        │   ├─ __call__(prompt) → str
        │   ├─ generate(prompts) → LLMResult
        │   ├─ agenerate(prompts) → LLMResult
        │   ├─ stream(prompt) → Iterator[str]
        │   └─ astream(prompt) → AsyncIterator[str]
        │
        └─── Tongyi (langchain_community)
                │
                ├─ 属性:
                │   ├─ client: dashscope.Generation
                │   ├─ model_name: str = "qwen-plus"
                │   ├─ model_kwargs: Dict[str, Any]
                │   ├─ top_p: float = 0.8
                │   ├─ dashscope_api_key: str
                │   ├─ streaming: bool = False
                │   └─ max_retries: int = 10
                │
                ├─ 验证方法:
                │   └─ validate_environment() - 初始化时验证
                │
                ├─ 实现的抽象方法:
                │   ├─ _generate() - 同步生成
                │   ├─ _agenerate() - 异步生成
                │   ├─ _stream() - 流式生成
                │   └─ _astream() - 异步流式生成
                │
                ├─ 辅助方法:
                │   ├─ _default_params - 默认参数
                │   ├─ _invocation_params() - 调用参数
                │   ├─ _generation_from_qwen_resp() - 响应解析
                │   └─ _chunk_to_generation() - chunk转换
                │
                └─ 属性方法:
                    ├─ _llm_type → "tongyi"
                    ├─ lc_secrets → {"dashscope_api_key": ...}
                    └─ _identifying_params → {...}

实例化流程:
    
    llm = Tongyi(dashscope_api_key="sk-xxx")
    
    1. Pydantic 验证器启动
       ↓
    2. root_validator() 触发
       ↓
    3. validate_environment(values)
       ├─ 获取 API Key (参数或环境变量)
       ├─ 检查 dashscope 包
       ├─ 检查 SDK 版本
       └─ 创建 client = dashscope.Generation
       ↓
    4. 实例化完成
       ↓
    5. llm 对象可用
    """)
    
    print()
    print("=" * 80)
    print()

if __name__ == "__main__":
    print_flow_diagram()
    print_retry_mechanism()
    print_class_structure()
    
    print("📚 完整分析文档:")
    print("   /Users/it/debao.huang/langchain_project/LLM_integrated/docs/TONGYI_SOURCE_ANALYSIS.md")
    print()
