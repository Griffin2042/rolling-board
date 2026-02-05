# 营销知识图谱 MCP 服务器 - Demo 说明

## 概述

这是一个基于 `search_inference_chains` 工具需求的 demo 框架，帮助你快速上手复杂的 MCP 工具开发。

## 文件结构

```
E:/mcp_proj/
├── knowledge_graph_server.py   # 主要的MCP服务器实现
├── run_kg_server.bat          # 启动脚本
└── DEMO_README.md             # 本文档
```

## 已实现的工具

### 1. search_inference_chains (核心工具)
- **用途**: 检索可迁移的推理链
- **参数**:
  - `query` (str): 搜索查询，描述需要的策略或场景
  - `context` (dict, 可选): 品牌情境信息
  - `limit` (int, 默认5): 返回结果数量
  - `include_evidence` (bool, 默认False): 是否包含详细证据
- **返回**: 包含推理链列表、总数、摘要和推荐的字典

### 2. analyze_brand_context (辅助工具)
- **用途**: 分析品牌情境与约束
- **参数**:
  - `brief_text` (str): 用户的需求描述文本
  - `additional_info` (dict, 可选): 额外补充信息
- **返回**: 结构化的品牌情境信息

### 3. get_inference_chain (辅助工具)
- **用途**: 获取推理链详情
- **参数**:
  - `code` (str): 推理链的唯一标识码
- **返回**: 推理链的完整详细信息

## 如何使用

### 1. 启动服务器

在命令行中运行：
```bash
run_kg_server.bat
```

或直接运行：
```bash
python knowledge_graph_server.py
```

### 2. 在 MCP 客户端中连接

配置 MCP 客户端连接到此服务器，然后就可以调用工具了。

### 3. 调用示例

#### 示例 1: 搜索推理链
```python
result = search_inference_chains(
    query="如何提升品牌认知度",
    context={"industry": "快消品", "budget_range": "中等"},
    limit=3
)
```

#### 示例 2: 分析品牌情境
```python
context = analyze_brand_context(
    brief_text="我们是一个新锐美妆品牌，预算中等，想要在社交媒体上提升知名度"
)
```

#### 示例 3: 获取推理链详情
```python
chain = get_inference_chain(code="chain_001")
```

## 数据结构说明

### 推理链 (InferenceChain)
```python
{
    "code": "chain_001",           # 唯一标识码
    "title": "策略标题",
    "summary": "策略摘要",
    "why": {                        # 为什么这样做
        "核心逻辑": "...",
        "关键驱动": ["..."],
        "预期效果": "..."
    },
    "why_not": {                   # 为什么不那样做
        "风险": ["..."],
        "不适合场景": "..."
    },
    "boundaries": {                # 适用边界
        "适用行业": "...",
        "预算要求": "...",
        "禁忌": ["..."],
        "渠道要求": ["..."]
    },
    "industry": "...",
    "relevance_score": 0.85,
    "evidence_count": 12
}
```

## 下一步开发步骤

### 阶段1: 连接真实数据存储

1. **准备数据库**
   - 推理链数据表设计
   - 向量索引（用于语义搜索）
   - 元数据索引（用于过滤）

2. **实现真实查询逻辑**
   ```python
   # 在 search_inference_chains 中替换模拟数据
   async def search_inference_chains(...):
       # 1. 使用向量搜索查找相关推理链
       embeddings = await embed_query(query)
       results = await vector_search(embeddings, limit)
       
       # 2. 根据情境过滤
       if context:
           results = filter_by_context(results, context)
       
       # 3. 计算相关度分数
       results = rank_by_relevance(results, query, context)
       
       # 4. 构建返回结果
       return build_response(results)
   ```

### 阶段2: 完善其他工具

按照相同模式实现剩余工具：
- `get_chain_evidence`: 展开证据案例
- `get_mechanism`: 机制词典查询
- `validate_plan_draft`: 方案校验
- `compare_inference_chains`: 候选链对比

### 阶段3: 性能优化

- 添加缓存机制
- 异步查询优化
- 结果分页支持

## 关键技术点

### 1. Pydantic 数据验证
所有输入输出都使用 Pydantic 模型进行类型检查和验证。

### 2. FastMCP 装饰器
使用 `@mcp.tool` 装饰器定义工具，自动生成 schema。

### 3. 异步支持
所有工具都是异步的，使用 `async/await` 模式。

### 4. 上下文日志
使用 `ctx.info()` 向客户端发送日志信息。

## TODO 标记说明

代码中有多处 `# TODO:` 标记，这些都是需要你后续实现的地方：
- 真实数据库查询
- 向量搜索
- 情境过滤
- 相关度计算
- 证据获取

## 常见问题

**Q: 为什么返回的是模拟数据？**
A: 这是一个 demo 框架，用于帮助你理解工具结构和接口。实际数据查询需要根据你的数据库设计来实现。

**Q: 如何替换成真实数据？**
A: 找到代码中的 `# TODO:` 标记，按照注释说明实现对应的逻辑即可。

**Q: 工具参数和返回格式是固定的吗？**
A: 是的，根据设计文档的 JSON Schema 定义，这些是接口契约，必须保持一致。

**Q: 如何测试这个服务器？**
A: 启动服务器后，在任何支持 MCP 的客户端中连接，然后调用工具进行测试。

## 联系与支持

如有问题，请参考设计文档：
- 智小虎营销方案生成智能体修订设计.md (第5章 Tool 规格)
- 营销知识图谱设计文档.md (第9章 与 Agent 集成)
