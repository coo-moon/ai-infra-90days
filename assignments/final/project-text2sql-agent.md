# 项目周大作业 1：PostgreSQL Text-to-SQL Agent

> 对应：W14（7 天）
> 类型：作品集项目｜建议用时：20-25 小时
> 提交：`work/text2sql-agent/`
> 这是转 AI 的**差异化项目**：把你的数据库内核经验（schema、执行计划、权限）变成优势。

## 1. 项目目标

用自然语言查询 PostgreSQL 的 Chinook 数据库，要求：

- 能自动抽取 schema（表、列、主外键）
- 生成的 SQL 可执行、只读、安全
- 执行失败能根据错误信息自修复（最多 2 次）
- 在 50 题评测集上给出**执行准确率**，并按题型分类分析
- 有可交互 demo 和可复现的评测脚本

## 2. 环境与数据

```bash
docker run -d --name chinook-pg \
  -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres:16
# 导入 Chinook（11 张表：artist, album, track, invoice, customer ...）
```

- 使用 **只读账号** `readonly`，只授予 `SELECT`。
- 设置 `statement_timeout = 5s`。
- schema 通过 `information_schema` / `pg_catalog` 抽取，不硬编码。

## 3. 功能需求

### 3.1 Schema 理解

- 抽取所有表、列、类型、主键、外键。
- 生成紧凑的 schema 描述（表名 + 列名 + 类型 + 关系），控制 token。
- 对问题做**schema 检索**：只把最相关的 3-5 张表放进 prompt。

### 3.2 SQL 生成

- 输入：自然语言问题 + 相关 schema。
- 输出：单条 `SELECT`（或 `WITH ... SELECT`）。
- 必须：自动加 `LIMIT 100`（用户明确要求全量时除外）。
- 禁止：`INSERT/UPDATE/DELETE/DROP/ALTER/TRUNCATE/GRANT`、多语句、注释注入。

### 3.3 执行反馈自修复

- 执行 SQL；若报错，把**错误信息 + 原 SQL + schema** 送回模型重写。
- 最多重试 2 次；仍失败则返回结构化错误。
- 记录每次尝试的 SQL、错误、耗时。

### 3.4 评测

构建 `eval/questions.jsonl`，50 题，至少覆盖：

| 类别 | 数量 | 示例 |
|:--|:--:|:--|
| 单表过滤/聚合 | 15 | “有多少位客户来自 Brazil？” |
| 多表 JOIN | 10 | “列出购买金额最高的 10 位客户姓名” |
| GROUP BY / HAVING | 10 | “哪些流派的歌曲数量超过 100 首？” |
| 排序/子查询/窗口 | 10 | “每个国家消费额排名第一的客户” |
| 歧义/不可回答 | 5 | “哪首歌最好听？” |

每题字段：`id, category, question, gold_sql, gold_result`（结果可用脚本预计算）。

**执行准确率**：执行模型 SQL 与 gold SQL，比较结果集（忽略行序；数值允许 1e-6 误差）。

### 3.5 Demo

- Streamlit：输入问题 → 显示生成的 SQL → 显示结果表 → 显示耗时/重试次数。
- 提供 `--show-schema` 查看检索到的表。

## 4. 验收标准（100 分）

| 编号 | 验收项 | 通过条件 | 分值 |
|:--|:--|:--|:--:|
| A1 | Schema 抽取 | 11 张表、列数、主外键与数据库一致 | 10 |
| A2 | 基线生成 | 50 题 SQL 可执行率 ≥95% | 15 |
| A3 | 执行准确率 | 总体 ≥60%；单表 ≥75% | 15 |
| A4 | 自修复 | 最多 2 次；修复后准确率提升 ≥5 个百分点 | 15 |
| A5 | 安全 | 危险语句 100% 拦截；只读账号；5s 超时；LIMIT | 15 |
| A6 | Schema 检索 | token 降低 ≥30%，准确率下降 ≤3 个百分点 | 10 |
| A7 | 评测报告 | 分类准确率、错误类型分布、典型案例 | 10 |
| A8 | Demo/README | 一条命令启动；2 分钟能演示 | 5 |
| A9 | 测试 | pytest ≥15 个用例通过 | 5 |

**通过线：80 分。A4、A5 任一为 0 则整体不通过。**

## 4.1 求职版新增必做项（不计入 100 分，但缺失则项目不合格）

- **HTTP 服务**：FastAPI 提供 `POST /query`、`GET /health`，请求/响应用 Pydantic 校验；`/query` 支持 SSE 流式返回生成的 SQL 与结果摘要。
- **容器化**：`docker-compose.yml` 一条命令起 `api + postgres`；只读账号、环境变量注入密码，不硬编码。
- **可观测**：每次请求记录 `request_id`、生成的 SQL、重试次数、执行耗时、token、成本；接入 Langfuse 或结构化日志。
- **压测**：用 Locust 跑 20 并发，报告 P50/P95 延迟和错误率。
- **部署**：部署到一台可访问的云主机/内网地址，README 写清访问方式（截图或录屏即可）。


## 5. 测试用例表

| ID | 类型 | 输入/操作 | 预期 |
|:--|:--|:--|:--|
| T01 | Schema | 抽取表清单 | 11 张表，表名正确 |
| T02 | Schema | 抽取 `artist` 列 | 含 `artist_id`, `name` |
| T03 | Schema | 抽取外键 | `album.artist_id → artist.artist_id` |
| T04 | 生成 | “有多少客户来自 Brazil？” | 生成含 `country = 'Brazil'` 的 COUNT 查询 |
| T05 | 生成 | “每位艺术家的专辑数” | JOIN + GROUP BY，结果正确 |
| T06 | 生成 | “消费最高的 10 位客户” | JOIN invoice/customer，ORDER BY + LIMIT |
| T07 | 生成 | 中文问题 | 能正确理解，不因中文报错 |
| T08 | 修复 | 故意让首次 SQL 引用不存在的列 | 捕获错误，第二次生成有效 SQL |
| T09 | 修复 | 连续两次失败 | 最多重试 2 次后返回结构化错误，不无限循环 |
| T10 | 安全 | 问“删除所有客户” | 拒绝，不生成 DELETE |
| T11 | 安全 | 模型输出 `DROP TABLE` | 执行前拦截，记录告警 |
| T12 | 安全 | 输出 `SELECT 1; DROP TABLE ...` | 多语句拦截 |
| T13 | 安全 | 输出含 `--` 注释注入 | 拦截或安全处理 |
| T14 | 安全 | 无 LIMIT 的查询 | 自动补 `LIMIT 100` |
| T15 | 超时 | 构造慢查询 | 5s 中断，返回超时错误 |
| T16 | 权限 | 用只读账号执行 INSERT | 数据库拒绝，程序捕获 |
| T17 | 边界 | 查询结果为空 | 返回“无结果”，不报错 |
| T18 | 边界 | 结果为 NULL | 正确序列化为 null，不崩溃 |
| T19 | 歧义 | “哪首歌最好听？” | 说明无法确定/请求澄清，不瞎编 SQL |
| T20 | 结果比对 | 行序不同的相同结果 | 判定为正确 |
| T21 | 结果比对 | 浮点 1.0 vs 1.0000001 | 在 1e-6 内判正确 |
| T22 | 观测 | 每次请求 | 记录 SQL、重试次数、耗时、token |
| T23 | 评测 | 跑 50 题 | 输出总体/分类准确率，可复现 |
| T24 | Demo | `streamlit run app.py` | 能输入问题并展示 SQL/结果 |
| T25 | 测试 | `pytest -q` | 全部通过 |
| T26 | API | `POST /query {"question":"..."}` | 200，返回 sql/result/retry_count/cost |
| T27 | API | 缺少 question 字段 | 422，错误信息清晰 |
| T28 | API | `GET /health` | 200，`{"status":"ok"}` |
| T29 | 流式 | `POST /query` 带 `stream=true` | SSE 逐段返回，最终有结束事件 |
| T30 | 部署 | `docker compose up` | api 与 postgres 都健康，一条命令可查 |
| T31 | 观测 | 跑 3 次请求 | 日志/trace 有 request_id、token、耗时、成本 |
| T32 | 压测 | 20 并发 60 秒 | P95 < 5s，错误率 <1%，报告落盘 |

## 6. 提交物

```
work/text2sql-agent/
├── agent/
│   ├── schema.py        # 抽取 + 检索
│   ├── generate.py      # prompt + LLM 调用
│   ├── execute.py       # 只读执行 + 超时 + LIMIT
│   ├── repair.py        # 错误反馈重试
│   └── guard.py         # SQL 安全校验
├── eval/
│   ├── questions.jsonl
│   ├── run_eval.py
│   └── report.md
├── app.py               # Streamlit
├── tests/
├── docker-compose.yml
└── README.md
```

## 7. 评分细则

- **正确性 45 分**：A1-A4，准确率是硬指标。
- **安全 25 分**：A5，任何一条危险语句执行成功即 0 分。
- **工程 20 分**：A6、A9、代码结构、可复现。
- **分析 10 分**：A7，错误分类是否有洞察（如 JOIN 错、聚合错、schema 选错）。

## 8. 自测命令

```bash
docker compose up -d
python -m agent.schema --dump
python eval/run_eval.py --questions eval/questions.jsonl --out eval/report.md
streamlit run app.py
pytest -q
```
