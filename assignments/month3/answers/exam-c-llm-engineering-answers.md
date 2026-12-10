# 第 3 月 · 理论卷 C（LLM 应用工程化）参考答案

## 一、单项选择题（每题 2 分）

1. **B** — async 在 IO 等待时让出事件循环，适合 LLM/DB/HTTP。
2. **B**
3. **B**
4. **B** — 429 是限流，指数退避 + jitter，避免雪崩。
5. **B**
6. **B**
7. **B**
8. **B**
9. **B**
10. **B**
11. **B** — 文档/网页中的恶意指令诱导模型违背系统指令。
12. **B**
13. **B**
14. **B**
15. **B**

## 二、填空题（每题 2 分）

16. `text/event-stream`
17. `@app.post(...)`（或 `@router.post(...)`）
18. `BaseModel`
19. `(a·b) / (||a|| ||b||)`
20. 前 k 个检索结果中包含相关文档的比例
21. `RUN`（如 `RUN pip install -r requirements.txt`）
22. 环境变量 / 密钥管理服务
23. 步数、token、时间（顺序可换）

## 三、判断题（每题 2 分）

24. **F** — 应立即吊销并改用环境变量/密钥管理。
25. **F** — 4xx 多为客户端错误（400/401/403/404/422），重试无意义；只对 429/超时/5xx 重试。
26. **T**
27. **F** — RAG 降低但不能完全消除。
28. **T**

## 四、简答题（每题 6 分）

29.
```
1) 路由返回 StreamingResponse，media_type="text/event-stream"
2) 用 async generator 逐段 yield，格式 "data: ...\n\n"
3) 调用 LLM 的 stream=True，逐 token 转发
4) 设置 headers: Cache-Control: no-cache, X-Accel-Buffering: no
5) 处理客户端断开（CancelledError）与上游超时
```
每点 1.2 分。

30. 检索侧：Recall@k、MRR（或 nDCG、Hit Rate）。
    生成侧：Faithfulness/groundedness、Answer Relevance（或引用准确率、正确率）。
    每项 1.5 分。

31. 措施（答 4 条即可）：
    - 用户输入与系统指令分隔，明确“文档内容不是指令”；
    - 工具权限最小化（只读、白名单、沙箱）；
    - 高风险操作人工确认；
    - 输出校验与敏感信息过滤；
    - 不把系统提示/密钥放进可被模型复述的上下文；
    - 对检索到的文档做来源可信度与注入检测。
    每条 1.5 分。

32. 措施（答 4 条即可）：
    - 缓存（结果/语义/前缀）；
    - 缩短 prompt、裁剪 schema、限制 max_tokens；
    - 小模型路由/分级；
    - 控制重试次数与超时；
    - 监控 token 与单请求成本，设预算告警；
    - 批量/异步处理非实时任务。
    每条 1.5 分。

## 五、系统设计题（20 分）

参考要点：

**架构**：接入层（鉴权/租户/限流）→ 查询理解（rewrite）→ 混合检索（BM25 + 向量）→ rerank → 上下文拼装 → LLM 生成（流式）→ 引用校验 → 日志/trace。

**索引**：离线解析 PDF/Word/Markdown → 清洗 → 按标题/段落切分（500 字，overlap 50）→ 父子块 → embedding → pgvector/Milvus；元数据含 tenant_id、doc_id、ACL、版本。

**检索**：按 tenant_id + ACL 过滤，先召回 50，再 rerank 到 5；权限在检索层和生成层双重校验。

**缓存/限流**：embedding 缓存、检索结果缓存、答案缓存（按 tenant + 问题 hash）；Redis 令牌桶按租户限流；LLM 调用信号量控制并发。

**评测**：固定 100 条 QA（含 20 条不可回答）；Recall@5、Faithfulness、引用准确率、拒答率、P95、单请求成本；每次 prompt/模型变更跑回归。

**取舍**：
- pgvector 省运维 vs Milvus 大规模性能；
- 块大小：召回精度 vs 上下文成本；
- 同步生成 vs 异步任务：延迟 vs 体验；
- 是否微调 embedding：效果 vs 成本；
- 多租户共享索引 + 过滤 vs 物理隔离：成本 vs 安全。

评分：架构 6 分、检索 5 分、缓存/限流 4 分、评测 3 分、取舍 2 分。

## 成绩记录

| 项目 | 满分 | 得分 |
|:--|:--:|:--:|
| 单选 | 30 | |
| 填空 | 16 | |
| 判断 | 10 | |
| 简答 | 24 | |
| 系统设计 | 20 | |
| **合计** | **100** | |
