# 第 3 月大作业 · 项目：mini Transformer + RAG

> 对应：W11-W13（Transformer 原理、mini GPT、LLM 应用）
> 类型：个人项目｜建议用时：12-16 小时（可拆两个周末）
> 提交：`work/month3-mini-transformer-rag/`

## 1. 项目目标

把“看懂 Transformer”变成“写出来、训起来、用起来”：

- **Part A**：从零实现一个字符级 Transformer（不调用 `nn.Transformer`），训练并生成文本。
- **Part B**：基于这份文档库搭一个 RAG 问答，要求带引用、能拒答。
- 两个部分都要有测试和可复现命令。

---

## Part A：mini Transformer（60 分）

### A1. 功能要求

1. 字符级 tokenizer：从语料构建 `char2id` / `id2char`，支持 `encode` / `decode` 往返。
2. 模型结构（用 PyTorch，自己写模块）：
   - Token embedding + 可学习位置编码
   - N 个 Decoder Block：LayerNorm → 因果自注意力 → 残差 → LayerNorm → FFN → 残差
   - 输出层 `Linear(d_model, vocab_size)`
   - 建议默认：`d_model=128, n_heads=4, n_layers=4, block_size=128, dropout=0.1`
3. 训练：
   - 输入 `x` 与目标 `y = x` 右移一位
   - 交叉熵损失，AdamW，warmup + cosine（或固定学习率也可）
   - 支持 CPU 训练（小语料 10 分钟内可跑完）
4. 生成：
   - 支持 `temperature`、`top_k`
   - 固定 seed 时输出可复现
5. 保存/加载：
   - `checkpoint.pt` 包含 `state_dict`、模型超参、`char2id`
   - 加载后无需重新定义超参即可推理

### A2. 验收标准（60 分）

| 编号 | 验收项 | 通过条件 | 分值 |
|:--|:--|:--|:--:|
| A1 | 结构正确 | 不使用 `nn.Transformer`；注意力/FFN/残差/LayerNorm 均为自己实现 | 12 |
| A2 | 形状正确 | 所有张量形状测试通过（见测试用例） | 10 |
| A3 | 因果性 | 修改未来 token 不影响过去位置的输出 | 10 |
| A4 | 可训练 | 在 1000 行小语料上 loss 相比初始化下降 ≥60% | 10 |
| A5 | 过拟合检查 | 在 50 行小样本上可过拟合到 loss <0.5 | 6 |
| A6 | 生成 | 生成 200 字符不崩溃；温度/top-k 生效 | 6 |
| A7 | 保存加载 | 加载后同一 seed 生成结果一致 | 6 |

**通过线：Part A ≥ 42/60。**

### A3. 测试用例（Part A）

| ID | 类型 | 操作 | 预期 |
|:--|:--|:--|:--|
| TA01 | 单元 | `encode("abc")` → `decode` | 还原 "abc" |
| TA02 | 单元 | 空字符串 encode | 返回空列表，不报错 |
| TA03 | 形状 | batch=2, seq=16 输入 | logits 形状 `(2,16,vocab)` |
| TA04 | 形状 | attention 输出 | `(batch, seq, d_model)` |
| TA05 | 数值 | attention 权重沿最后一维求和 | 每行和 ≈1（softmax 后） |
| TA06 | 因果 | 改第 t+1 个 token，比较第 t 个位置输出 | 完全一致（或差 <1e-6） |
| TA07 | mask | 检查 mask 上三角 | 未来位置权重为 0 |
| TA08 | 梯度 | `loss.backward()` 后检查所有参数 | 都有非 None 梯度 |
| TA09 | 训练 | 固定 seed 跑 100 step | loss 单调下降（允许小幅波动） |
| TA10 | 过拟合 | 50 行样本训练 300 step | loss <0.5 |
| TA11 | 生成 | `generate(max_new_tokens=200)` | 长度=200，无异常 |
| TA12 | 复现 | 同一 seed 生成两次 | 文本完全一致 |
| TA13 | 保存 | save → load → generate | 与保存前一致 |
| TA14 | 设备 | CPU 上完整跑通 | 无 CUDA 依赖 |
| TA15 | 参数量 | 打印参数量 | 与手算一致（±0） |

### A4. 提交物（Part A）

```
part_a/
├── model.py          # Attention / Block / MiniGPT
├── tokenizer.py
├── train.py
├── generate.py
├── tests/test_model.py
├── data/corpus.txt
├── checkpoint.pt
└── README.md
```

---

## Part B：RAG 文档问答（40 分）

### B1. 功能要求

1. 语料：本仓库 `docs/` 与 `assignments/` 下的 Markdown（至少 10 个文件）。
2. 切分：按标题/段落切分，chunk 约 500 字符，overlap 50；记录 `source`、`chunk_id`。
3. 索引：embedding + 向量库（Chroma/FAISS 均可）；持久化到本地。
4. 检索：top-k=5，返回 `source` 与原文片段。
5. 生成：把检索片段拼进 prompt，要求**每个结论带 `[source]` 引用**；无相关证据时回答“资料中没有找到”。
6. 评测集：30 条问题（25 条可回答 + 5 条不可回答），写入 `eval/questions.jsonl`。

### B2. 验收标准（40 分）

| 编号 | 验收项 | 通过条件 | 分值 |
|:--|:--|:--|:--:|
| B1 | 切分 | chunk 非空、长度在 300-700 字符、元数据完整 | 6 |
| B2 | 检索 | 25 条可回答问题 Recall@5 ≥ 0.80 | 10 |
| B3 | 引用 | 回答中的引用 ID 必须存在于检索结果 | 8 |
| B4 | 拒答 | 5 条不可回答问题，≥4 条明确拒答 | 8 |
| B5 | 延迟 | 单次问答 P95 < 8 秒（不含首次建索引） | 4 |
| B6 | 测试 | ≥8 个 pytest 用例通过 | 4 |

**通过线：Part B ≥ 28/40；总分 ≥ 80。**

### B3. 测试用例（Part B）

| ID | 类型 | 操作 | 预期 |
|:--|:--|:--|:--|
| TB01 | 切分 | 对 1 个 md 切分 | 无空 chunk；每块有 source/chunk_id |
| TB02 | 切分 | 超长段落 | 被切开且 overlap=50 |
| TB03 | 索引 | 建库后统计 | 向量数 = chunk 数 |
| TB04 | 检索 | 查询“Transformer 为什么要位置编码” | top-5 含 attention 相关文档 |
| TB05 | 检索 | top-k=5 | 返回恰好 5 条（库足够大时） |
| TB06 | 引用 | 生成回答 | 每个 `[source]` 都能在检索结果中找到 |
| TB07 | 拒答 | 问“火星票价多少” | 回答“资料中没有找到” |
| TB08 | 空库 | 无索引时查询 | 明确报错，不崩溃 |
| TB09 | 持久化 | 重启后加载索引 | 检索结果一致 |
| TB10 | 延迟 | 10 次查询 | P95 < 8s |
| TB11 | 评测 | 跑 eval 脚本 | 输出 Recall@5、引用准确率、拒答率 |

### B4. 提交物（Part B）

```
part_b/
├── ingest.py         # 切分 + 建索引
├── rag.py            # 检索 + 生成 + 引用
├── eval.py
├── eval/questions.jsonl
├── eval/results.md
├── tests/test_rag.py
└── README.md
```

---

## 总体评分

| 部分 | 分值 | 通过线 |
|:--|:--:|:--:|
| Part A mini Transformer | 60 | 42 |
| Part B RAG | 40 | 28 |
| **合计** | **100** | **80** |

## 自测命令

```bash
# Part A
python part_a/train.py --data part_a/data/corpus.txt --steps 1000
python part_a/generate.py --ckpt part_a/checkpoint.pt --prompt "人工智能" --tokens 200
pytest part_a/tests -q

# Part B
python part_b/ingest.py --docs docs assignments
python part_b/eval.py --questions part_b/eval/questions.jsonl
pytest part_b/tests -q
```
