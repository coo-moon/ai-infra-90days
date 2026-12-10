# AI Infra 转型：105 天 AI 基础 + 项目实战

> 面向 **数据库内核工程师（TP / OLAP）转 AI** 的从零路线。
> 2026-12-14 → 2027-03-28，工作日 1.5h、周末 4h，合计约 230h。
> 目标不是“会调 API”，而是把 Python、数学、机器学习、深度学习、Transformer 的地基打牢，最后用两个可展示的项目进入 LLM 应用 / AI Infra。

## 仓库导航

| 内容 | 位置 |
|:--|:--|
| 计划正文（本页） | `README.md` |
| 每日计划表（可筛选/打卡） | [`docs/AI基础与项目105天计划.xlsx`](docs/AI基础与项目105天计划.xlsx) |
| 计划 Markdown 备份 | [`docs/plan.md`](docs/plan.md) |
| 每月大作业与试卷 | [`assignments/`](assignments/) |
| 日常练习代码 | `Python/`、`work/` |

## 每月大作业

每个月一个“大作业”，理论月出考卷，项目月出可验收的项目。

| 月份 | 覆盖周次 | 理论考卷 | 项目作业 | 通过线 |
|:--|:--|:--|:--|:--|
| 第 1 月 | W1-W4（Python + 数学） | [Python 卷](assignments/month1/exam-a-python.md) · [数学卷](assignments/month1/exam-b-math.md) | [命令行单词本 v2](assignments/month1/project-cli-wordbook.md) | 两卷均 ≥80；项目 ≥80 |
| 第 2 月 | W5-W8（ML + 神经网络） | [机器学习卷](assignments/month2/exam-a-ml.md) · [神经网络卷](assignments/month2/exam-b-nn.md) | [泰坦尼克端到端 ML Pipeline](assignments/month2/project-titanic.md) | 两卷均 ≥80；项目 ≥80 |
| 第 3 月 | W9-W13（PyTorch + Transformer + LLM） | [深度学习卷](assignments/month3/exam-a-dl-pytorch.md) · [Transformer/LLM 卷](assignments/month3/exam-b-transformer-llm.md) | [mini Transformer + RAG](assignments/month3/project-mini-transformer-rag.md) | 两卷均 ≥80；项目 ≥80 |
| 项目周 | W14-W15 | — | [Text-to-SQL Agent](assignments/final/project-text2sql-agent.md) · [Agent 系统](assignments/final/project-agent-system.md) | 两项均 ≥80 |

> 考卷满分 100，题目多、单题分值小，覆盖当月的全部知识点；答案在 `answers/` 目录，建议做完再对。
> 项目作业都附有 **验收标准 + 测试用例表 + 评分 rubric**，按表逐项自测。

## 数学要求：做 LLM 应用开发要懂多少？

先给结论：**做 LLM 应用开发（RAG / Agent / prompt / 业务集成），不需要微积分，线代和神经网络只需要“能读懂概念”的程度；但要把 RAG、评估、微调调优做好，线代和神经网络直觉会明显加分。真正需要硬数学的是训练、推理优化和 AI Infra。**

| 岗位方向 | 微积分 | 线性代数 | 神经网络 | 说明 |
|:--|:--|:--|:--|:--|
| LLM 应用 / RAG / Agent | 不需要 | 理解向量、余弦相似度、矩阵乘即可 | 理解 attention、embedding、上下文即可 | 日常是工程：切分、检索、评测、并发、成本 |
| 微调 / 模型训练 | 需要（链式法则、梯度） | 需要（矩阵运算、维度） | 需要（反向传播、损失） | 要能看懂训练曲线和超参 |
| 推理优化 / AI Infra | 需要 | 需要 | 需要 | 还要 CUDA、显存、并行、量化 |
| 算法研究 | 需要较深 | 需要较深 | 需要较深 | 通常要求论文/科班背景 |

这份计划里的数学只讲“够用”：W4 的矩阵、梯度、链式法则、概率与熵，是为了让你能手写回归、看懂反向传播和 Transformer 公式，不是数学系课程。**不要因为数学没学完就不敢做应用项目**——应用开发先跑起来，遇到不懂的公式再回来补。

## 怎么用这个仓库

1. 每周日晚上看 `docs/AI基础与项目105天计划.xlsx` 的下一周任务，标好每天的时间块。
2. 每天在 `work/Dxx/` 下写代码（目录可自建），当天 commit 一次。
3. 每 4 周做一次大作业：先闭卷做试卷，再对答案；项目按 `project-*.md` 的验收表逐项打勾。
4. 考卷低于 80 分不要进入下个月，先把错题所在的知识点重学一遍。
5. 项目跑不起来就先修，不要开始下一周。

## 学习原则

- **宁慢勿跳**：某周超时 30%，整体顺延一周，不压缩下一周。
- **每天必须动手**：看视频不算学习，每天至少 30 分钟敲代码。
- **每个概念用自己的话写 3 句**，写不出来就是没学会。
- **卡点 30 分钟原则**：卡住超过 30 分钟先记录、跳过，周日集中解决。
- **每周一个可运行产出**，跑不起来不算完成。

---

# 计划正文

## AI 基础 + 项目实战 105 天学习计划（慢速打地基版）

> 2026-12-14 → 2027-03-28｜工作日 1.5h、周末 4h，合计约 230h｜Python 零基础、AI 零基础适用

### 这份计划怎么排的

- **节奏**：每周只推进一个主题；每个概念都配练习；第 8 周整周复习 + 春节休息
- **顺序**：Python → 数据工具 → 数学 → 机器学习 → 深度学习 → Transformer → LLM 应用
- **门槛**：假设你 Python 零基础、AI 零基础；不要求 C++，不要求 GPU
- **产出**：每周一个可运行的小项目；5 个里程碑；结课有 3 个可展示作品
- **不在本期**：AI Infra、分布式训练、CUDA、Agent 工程化——放在下一个 90 天

### 五个阶段

| 阶段 | 主题 | 核心内容 |
|:--|:--|:--|
| 第 1 月（W1-W4） | Python + 数据工具 + 数学 | Python 语法、文件/类/模块、NumPy/Pandas/Matplotlib、线代/微积分/概率 |
| 第 2 月（W5-W8） | 机器学习 + 神经网络 + 缓冲 | 线性/逻辑回归、评估、经典 ML、泰坦尼克项目、numpy 手写 MLP、春节复习 |
| 第 3 月（W9-W13） | PyTorch + Transformer + LLM 应用 | PyTorch、CNN/迁移学习、Attention 论文精读、mini Transformer、RAG/Agent 结课 |
| 项目周（W14-W15） | 两个可展示的项目 | PostgreSQL Text-to-SQL Agent；手写 ReAct Agent 系统；评测、文档与作品集 |

### 15 周总览

| 周 | 主题 | 学完能做什么 | 课程/书 | 博客/论文 | 练习 | 周末产出 |
|:--|:--|:--|:--|:--|:--|:--|
| W1 | Python 基础语法 | 能独立写出 100 行以内的小工具 | 廖雪峰 1-7 章 / CS50P | — | 每天 5-10 道小程序题 | 命令行单词本 |
| W2 | Python 进阶 | 会用文件、异常、类、模块和虚拟环境 | 廖雪峰 8-12 章 | pytest 入门 | CSV 统计 CLI + 3 个单元测试 | CSV 统计工具 |
| W3 | NumPy / Pandas / Matplotlib | 能做一份完整的数据分析 | NumPy 官方 / Pandas 10min | — | 泰坦尼克数据 10 问 | 数据分析 Notebook |
| W4 | 数学基础 | 理解矩阵、梯度、链式法则、概率与熵 | 3B1B 线代/微积分 | — | 手写标量 autodiff | 一页纸公式表 |
| W5 | 机器学习核心 | 理解并手写线性/逻辑回归、梯度下降 | 李宏毅 1-5 讲 / d2l | Ruder 梯度下降综述 | 3 组学习率对比 | 回归对比报告 |
| W6 | 经典 ML 与项目 | 能独立完成一个 ML 项目 | 李宏毅 / sklearn 文档 | Domingos《ML 经验法则》 | 泰坦尼克完整流程 | M1 项目报告 |
| W7 | 神经网络与反向传播 | 能手推并用 numpy 实现 MLP | 《深度学习入门》3-6 章 | Karpathy 反向传播 | MNIST 训练到 >95% | numpy MLP |
| W8 | 缓冲 + 春节 | 把前 7 周的地基夯实 | 复习前 7 周 | — | 重做错题 | 问题清单 |
| W9 | PyTorch 入门 | 能用 PyTorch 独立训练模型 | PyTorch 官方教程 / 小土堆 | — | MNIST MLP >97% | PyTorch 版 MLP |
| W10 | 深度学习进阶 | 理解优化器/正则/CNN，能迁移学习 | CS231n / d2l | LeCun《Deep Learning》综述 | 图像分类项目 | M2 项目报告 |
| W11 | Transformer 原理 | 能手写 attention，讲清论文每一节 | Attention 论文 / Illustrated Transformer | 论文精读 | 手写 attention + 架构图 | M3 图解笔记 |
| W12 | mini Transformer | 能训练一个字符级 Transformer | Annotated Transformer / nanoGPT | The Annotated Transformer | 文本生成 | 可运行的 mini GPT |
| W13 | LLM 应用与结课 | 能搭 RAG + 简单 Agent | llm-universe / API 文档 | Illustrated GPT-2 | RAG 问答 | M4 结课项目 |
| W14 | 项目一：PostgreSQL Text-to-SQL Agent | 能独立完成 schema 抽取、SQL 生成、执行反馈自修复与评测 | PostgreSQL 文档 / DIN-SQL | DIN-SQL / BIRD 指标 | 50 题评测 + 错误分析 | SQL Agent + 评测报告 |
| W15 | 项目二：简易 Agent 系统 | 能手写 ReAct 循环、工具层、trace 与评测 | ReAct 论文 / API 文档 | ReAct / Building Effective Agents | 10 任务 golden set | 数据分析助手 + 作品集 |

### 每日时间模板

| 时间段 | 时长 | 内容 |
|:--|:--|:--|
| 工作日 20:00-21:30 | 1.5h | 20min 看课/书 → 50min 动手写 → 20min 笔记/复习 |
| 通勤/午休 | 20min | 听视频课或翻昨天的笔记（不写代码） |
| 周六 09:00-13:00 | 4h | 2.5h 项目 → 1h 补进度 → 0.5h 写 README |
| 周日 09:00-13:00 | 4h | 1h 复盘/自测 → 2h 项目收尾 → 1h 博客/论文 |
| 周日晚上 | 30min | 列下周计划，检查资料是否齐全 |

### 学习方法

- **先跑通，再理解**：任何代码先照着敲一遍跑通，再回头逐行理解；不要一上来死磕公式。
- **用自己的话复述**：每学一个概念，合上资料写 3 句话解释它；写不出来 = 没学会。
- **每天必须动手**：看视频不算学习。每天至少 30 分钟敲代码，哪怕只是改参数。
- **每周一次自测**：周日不看资料做题；错题写进错题本，下周第一天重做。
- **论文读法**：先读摘要、图、结论，再逐节读；不懂的公式标记后跳过，第二遍再补。
- **卡点 30 分钟原则**：同一个问题卡 30 分钟就记录下来先跳过，周日集中解决或直接问。
- **不囤资料**：每周只用当周指定的 2-3 个资料；收藏夹里再多也不看。
- **产出驱动**：每周必须有一个能运行/能展示的东西，否则这周不算完成。

### 里程碑与验收

#### M1（第 6 周末，D42）：Python + 数学 + 机器学习基础

- 验收：1) 不查资料写出 100 行以内的 Python 小工具；2) 手写线性/逻辑回归并解释梯度下降；3) 独立完成泰坦尼克项目（EDA/特征/模型/评估）；4) 能解释过拟合、偏差方差、Precision/Recall
- 说明：不达标不要进入深度学习，先补 W1-W6

#### M2（第 10 周末，D70）：深度学习 + PyTorch

- 验收：1) 手推两层 MLP 反向传播；2) PyTorch 完成 MNIST MLP/CNN，测试准确率 >97%/98%；3) 完成图像分类项目报告；4) 能解释优化器/BN/Dropout 的作用
- 说明：这是从“会调包”到“懂原理”的分水岭

#### M3（第 11 周末，D77）：Transformer 原理

- 验收：1) 手写 scaled dot-product + multi-head attention 并通过数值测试；2) 逐段讲清 Attention 论文；3) 画出架构图并解释每个模块；4) 一页纸公式 + 图解笔记
- 说明：Transformer 是后面所有 LLM 工作的地基

#### M4（第 13 周末，D91）：mini Transformer + LLM 应用

- 验收：1) 训练字符级 Transformer 生成文本；2) 搭一个可用的 RAG 文档问答；3) 写一篇图解 Transformer 博客；4) 结课项目 + 下一阶段路线
- 说明：作品集 > 证书；这三个产出足够支撑一次转岗面试

#### M5（第 15 周末，D105）：两个可展示的项目

- 验收：1) Text-to-SQL 在 50 题上执行准确率 ≥60%，且有 baseline 对比与错误分析；2) Agent 10 任务成功率 ≥70%，有 trace、步数与成本数据；3) 两个项目都能一条命令跑起来；4) README + 架构图 + 2 分钟 demo + 技术博客
- 说明：这两个项目直接写进简历；没有指标的项目不算完成


### 91 天逐日计划

| 天 | 日期 | 周 | 主题 | 主任务 | 练习 | 资料 | 产出 |
|:--|:--|:--|:--|:--|:--|:--|:--|
| D1 | 2026-12-14 | W1 | 环境 + 第一行代码 | 安装 Python 3.12 与 VS Code；配置终端；学 print、变量、四种基本类型、类型转换 | 写 8 个小程序：温度转换、BMI、自我介绍、单位换算等，保存为 day01.py | 廖雪峰 1-2 章；CS50P Week 0 | day01.py 能运行，环境可用 |
| D2 | 2026-12-15 | W1 | 输入输出与条件判断 | input 与 f-string 格式化；if/elif/else；比较与逻辑运算符；布尔短路 | 10 题：奇偶判断、成绩等级、闰年、三数最大值、简易计算器 | 廖雪峰 3-4 章；Python-100-Days Day1-3 | 10 题全部跑通 |
| D3 | 2026-12-16 | W1 | 循环 | for/while/range；break/continue；嵌套循环；计数器与累加器模式 | 九九乘法表、FizzBuzz、猜数字、1-100 求和、判断素数 | 廖雪峰 5 章；Python-100-Days Day4-5 | 5 个练习 + 笔记 |
| D4 | 2026-12-17 | W1 | 列表与元组 | 列表增删改查、切片、排序、遍历；元组不可变；可变对象的引用问题 | 8 题：去重、最大最小、反转、合并有序列表、列表推导式 | 廖雪峰 6 章；Python Tutor 可视化 | 8 题 + 一段可视化截图 |
| D5 | 2026-12-18 | W1 | 字典与集合 | dict 增删改查、遍历、items/get；set 交并差；哈希表直觉 | 词频统计、两数之和、内存版成绩管理 | 廖雪峰 7 章 | 词频统计脚本 |
| D6 | 2026-12-19 | W1 | 周六项目：命令行单词本 | 需求拆解；dict/list 存数据；增删改查；JSON 读写；异常处理 | 完成项目 + README（如何运行、功能、示例） | 本周笔记；Python 官方 json 文档 | 单词本可用，支持增删查改 |
| D7 | 2026-12-20 | W1 | 复盘与自测 | 重做本周错题；20 题自测；整理笔记 | 写《Python 第一周：10 个坑与 10 个收获》 | 本周全部资料 | 笔记 + 自测 ≥16/20 |
| D8 | 2026-12-21 | W2 | 文件与异常 | open/with/编码；读写 txt/csv/json；try/except/else/finally；常见异常类型 | 读 CSV 统计行列；把错误写进日志文件 | 廖雪峰 8-9 章 | 读写脚本 + 异常处理 |
| D9 | 2026-12-22 | W2 | 模块、包与虚拟环境 | import/from/__name__；venv 创建激活；pip 与 requirements.txt；用 requests 调 API | 建 venv、装 requests、调用公开 API 并保存 JSON | 廖雪峰 10 章；Python 官方 venv 文档 | 虚拟环境 + API 脚本 |
| D10 | 2026-12-23 | W2 | 函数进阶 | 默认参数、关键字参数、*args/**kwargs；返回值；作用域；lambda/map/filter | 把前 8 天代码重构成函数；写 5 个可复用工具函数 | 廖雪峰 11 章 | 重构后的代码 |
| D11 | 2026-12-24 | W2 | 类与对象 | class/__init__/self/实例属性/方法；继承；__str__；dataclass | 用类重写单词本（Word 与 WordBook 两个类） | 廖雪峰 12 章；Python 官方 dataclasses | 面向对象版单词本 |
| D12 | 2026-12-25 | W2 | 标准库与调试 | pathlib/os/datetime/collections/json；print 调试；pdb 与 VS Code 断点；PEP8 | 用断点调一个故意写错的程序；用 black 格式化代码 | Python 官方标准库速览；pytest 文档（预习） | 调试记录 + 格式化代码 |
| D13 | 2026-12-26 | W2 | 周六项目：CSV 统计 CLI | argparse；读 CSV；过滤/排序/TopN/分组；异常处理；pytest 写 3 个测试 | 完成项目 + README + 测试通过 | Python 官方 argparse；pytest 文档 | CLI 可运行，测试通过 |
| D14 | 2026-12-27 | W2 | 复盘与重构 | 代码 review；拆分函数；加类型注解；对比第一周代码 | 写《我的 Python 代码 review 清单》 | 本周代码 | 重构提交 + 清单 |
| D15 | 2026-12-28 | W3 | NumPy 基础 | ndarray 创建、形状、dtype、索引、切片、reshape | 20 个数组操作；用数组算均值/方差/最大最小值 | NumPy 官方 beginner guide | 20 个操作练习 |
| D16 | 2026-12-29 | W3 | NumPy 运算 | 广播、向量化、矩阵乘、axis 聚合、布尔索引 | 用向量化替代 3 个 for 循环，比较耗时 | NumPy 官方 broadcasting | 速度对比表 |
| D17 | 2026-12-30 | W3 | Pandas 基础 | Series/DataFrame；read_csv；head/info/describe；选择与筛选 | 加载泰坦尼克数据，回答 10 个问题 | Pandas 10 minutes；Kaggle Titanic | 10 个问题的答案 |
| D18 | 2026-12-31 | W3 | Pandas 进阶 | 缺失值、重复值、类型转换；groupby/agg；merge；排序 | 分组统计 + 透视表 | Pandas 官方 user guide | 分组分析代码 |
| D19 | 2027-01-01 | W3 | Matplotlib 画图 | 折线、散点、柱状、直方图；标题/标签/图例；子图 | 画 4 张图并保存 PNG | Matplotlib 官方教程 | 4 张图 |
| D20 | 2027-01-02 | W3 | 周六项目：数据分析 | 选一份 CSV；提出问题→清洗→分析→可视化→结论 | 完成 Jupyter Notebook | 本周全部资料 | Notebook 可运行 |
| D21 | 2027-01-03 | W3 | 复盘与报告 | 整理 Notebook；检查图表是否清楚；写结论 | 500 字分析报告 | 自己的 Notebook | 报告 + 项目 v1 |
| D22 | 2027-01-04 | W4 | 向量与矩阵 | 向量、点积、范数；矩阵乘、转置、单位矩阵；用 numpy 验证 | 手算 5 个矩阵乘法，代码验证 | 3B1B 线代 1-4；NumPy 线代 | 手算 + 代码对照 |
| D23 | 2027-01-05 | W4 | 线性变换与特征值 | 线性变换的几何直觉；秩与逆；特征值/特征向量直觉 | 用 numpy 算特征值；写 3 条直觉总结 | 3B1B 线代 5-8 | 3 条直觉 + 代码 |
| D24 | 2027-01-06 | W4 | 导数与梯度 | 导数定义、常见导数、偏导、梯度；数值微分 | 用 Python 数值求导验证 5 个函数 | 3B1B 微积分；《深度学习入门》附录 | 数值求导脚本 |
| D25 | 2027-01-07 | W4 | 链式法则与计算图 | 链式法则；计算图；手写标量 autodiff（Value 类） | 对 sin(x)*x^2 求导，与解析解对比 | 3B1B 反向传播；micrograd 前 30 分钟（选） | mini autodiff 可用 |
| D26 | 2027-01-08 | W4 | 概率基础 | 随机变量、分布、期望、方差；条件概率、贝叶斯；独立 | 模拟掷骰子/正态分布，验证期望与方差 | 3B1B 概率（选）；《深度学习入门》补充 | 模拟脚本 + 结论 |
| D27 | 2027-01-09 | W4 | 信息论：熵与交叉熵 | 熵、交叉熵、KL 散度；最大似然直觉 | 计算两个分布的交叉熵；解释分类为何用交叉熵 | 中文博客：交叉熵直观解释 | 一页纸笔记 |
| D28 | 2027-01-10 | W4 | 复盘 + 公式表 | 整理一页纸公式表；重做错题 | 自测 15 题 | 本周笔记 | 公式表 + 自测 |
| D29 | 2027-01-11 | W5 | 机器学习地图 | 监督/无监督/强化；特征与标签；训练/验证/测试；过拟合概念 | 用自己的话解释 5 个概念；画一张 ML 流程图 | 李宏毅 ML2023 第 1 讲；d2l 1-2 章 | 概念图 |
| D30 | 2027-01-12 | W5 | 线性回归 | 模型、MSE 损失、闭式解；numpy 实现 | 合成数据拟合，画回归线 | 李宏毅 第 2-3 讲；d2l 3.1-3.2 | linreg.py + 图 |
| D31 | 2027-01-13 | W5 | 梯度下降 | 梯度、学习率、迭代；batch 与 SGD；手写训练循环 | 对比 3 个学习率的收敛曲线 | 3B1B 梯度下降；Ruder 博客 | 三条 loss 曲线 |
| D32 | 2027-01-14 | W5 | 逻辑回归 | sigmoid、交叉熵、决策边界；numpy 实现二分类 | 二维数据训练，画决策边界 | 李宏毅 第 4 讲；d2l 3.3 | logreg.py + 决策边界图 |
| D33 | 2027-01-15 | W5 | 过拟合与正则化 | 偏差-方差；L1/L2；训练/验证曲线；早停 | 多项式回归演示过拟合与正则化 | 李宏毅 第 5 讲；d2l 4.4 | 对比实验图 |
| D34 | 2027-01-16 | W5 | 周六项目：回归对比 | numpy 与 sklearn 分别实现线性/逻辑回归；对比损失、指标、代码量 | 写报告：数据/方法/结果/结论 | sklearn 文档；d2l 3.1-3.3 | 报告 + 代码 |
| D35 | 2027-01-17 | W5 | 复盘与自测 | 整理 ML 公式与代码模板；20 题自测 | 错题重做 | 本周笔记 | 模板 + 自测 |
| D36 | 2027-01-18 | W6 | KNN | 距离度量、K 的选择、优缺点；sklearn 实现 | 鸢尾花分类，画 K 与准确率曲线 | sklearn KNN 文档 | 曲线 + 结论 |
| D37 | 2027-01-19 | W6 | 决策树 | 信息增益、Gini、剪枝；sklearn 实现 | 可视化一棵树，调 max_depth | sklearn 决策树文档 | 树图 + 分析 |
| D38 | 2027-01-20 | W6 | 随机森林与集成 | Bagging/Boosting 直觉；特征重要性 | 随机森林 vs 单棵树对比 | sklearn 集成文档 | 对比表 |
| D39 | 2027-01-21 | W6 | 无监督学习 | KMeans 与 PCA 的直觉和应用 | 对数据聚类并可视化；PCA 降到 2 维 | sklearn 聚类/PCA 文档 | 两张图 |
| D40 | 2027-01-22 | W6 | 特征工程 | 标准化、归一化、独热编码、缺失值、特征交叉 | 对泰坦尼克数据做特征工程 | Kaggle Learn Feature Engineering | 处理后的数据集 |
| D41 | 2027-01-23 | W6 | 周六项目：泰坦尼克 | EDA→特征→模型→评估→结论；至少试 3 个模型 | 提交 Kaggle（可选）+ 项目报告 | Kaggle Titanic；sklearn 文档 | 项目 + 报告 |
| D42 | 2027-01-24 | W6 | M1 验收 | 对照 M1 标准自检；补最弱的 2 项 | 写 M1 总结：会了什么、还差什么 | 全部笔记 | M1 验收通过 |
| D43 | 2027-01-25 | W7 | 感知机与 MLP | 感知机→多层网络；为什么需要非线性；常见激活函数 | 手算一个 2 层网络的前向传播 | 3B1B 神经网络 1-2；《深度学习入门》3 章 | 手算过程 |
| D44 | 2027-01-26 | W7 | 前向传播 | 矩阵形式的前向；batch；输出层设计 | numpy 实现 2 层 MLP 的前向 | 《深度学习入门》3 章 | forward.py |
| D45 | 2027-01-27 | W7 | 损失函数 | MSE 与交叉熵；为什么分类用交叉熵；数值稳定性 | 实现并对比两个损失函数 | 《深度学习入门》4 章 | loss.py |
| D46 | 2027-01-28 | W7 | 反向传播（手推） | 链式法则逐层推导；梯度形状；整理一页纸推导 | 手推 2 层 MLP 的梯度 | 3B1B 反向传播；《深度学习入门》5 章 | 一页纸推导 |
| D47 | 2027-01-29 | W7 | 反向传播（代码） | numpy 实现完整 MLP 训练（MNIST 子集） | 训练到测试准确率 >95% | 《深度学习入门》5-6 章 | mlp_numpy.py |
| D48 | 2027-01-30 | W7 | 周六：训练调试 | 梯度消失/爆炸/初始化；学习率；调参方法 | 对比不同初始化与学习率的训练曲线 | 本周代码；d2l 6 章（选） | 对比报告 |
| D49 | 2027-01-31 | W7 | 复盘 | 整理手推与代码；读 Karpathy 反向传播博客 | 写《我理解的 backprop》 | Karpathy 博客；本周笔记 | 博客笔记 |
| D50 | 2027-02-01 | W8 | 复习 Python | 重做 10 道错题；复习文件与类 | 一小时重写单词本 | 前 3 周笔记 | 重写完成 |
| D51 | 2027-02-02 | W8 | 复习 NumPy/Pandas | 重做数据分析项目中的 3 个操作 | 不看代码复现 groupby/merge | 第 3 周笔记 | 复现成功 |
| D52 | 2027-02-03 | W8 | 复习数学 | 重做梯度推导；复习矩阵乘与链式法则 | 默写公式表 | 第 4 周笔记 | 默写 ≥80% |
| D53 | 2027-02-04 | W8 | 复习机器学习 | 重做线性/逻辑回归；复习评估指标 | 手算一个混淆矩阵 | 第 5-6 周笔记 | 手算正确 |
| D54 | 2027-02-05 | W8 | 除夕：休息 | 不安排学习，陪家人 | — | — | 休息 |
| D55 | 2027-02-06 | W8 | 春节：休息 | 不安排学习 | — | — | 休息 |
| D56 | 2027-02-07 | W8 | 轻量复盘 | 翻一翻前 7 周笔记；整理没弄懂的 5 个问题 | 把问题写进下一阶段清单 | — | 问题清单 |
| D57 | 2027-02-08 | W9 | PyTorch 张量 | tensor 创建、形状、device、dtype、索引、广播 | 把 NumPy 练习用 tensor 重写 10 个 | PyTorch 官方 Quickstart | tensor 练习 |
| D58 | 2027-02-09 | W9 | autograd | requires_grad、backward、计算图、梯度累加 | 与手写梯度对比（线性回归） | PyTorch autograd 教程 | 梯度对比 |
| D59 | 2027-02-10 | W9 | nn.Module 与训练循环 | nn.Linear、损失、优化器、zero_grad/step | 写第一个完整训练脚本 | PyTorch 官方训练流程教程 | train.py 跑通 |
| D60 | 2027-02-11 | W9 | Dataset 与 DataLoader | Dataset/DataLoader/transforms/batch | 加载 MNIST，检查 batch 形状 | PyTorch DataLoader 教程 | 数据加载代码 |
| D61 | 2027-02-12 | W9 | MNIST MLP | 训练、评估、保存、加载 | 测试集准确率 >97% | PyTorch 官方示例 | 模型文件 + 准确率 |
| D62 | 2027-02-13 | W9 | 周六：训练技巧 | lr schedule、早停、TensorBoard、GPU | 对比 3 组超参 | PyTorch 文档；TensorBoard 教程 | 对比表 |
| D63 | 2027-02-14 | W9 | 复盘 | 把 numpy MLP 改写成 PyTorch，对比差异 | 写《从 numpy 到 PyTorch 的 5 个差异》 | 本周代码 | 笔记 |
| D64 | 2027-02-15 | W10 | 优化器 | SGD、Momentum、Adam、AdamW 的区别与适用场景 | 同一模型跑 4 组优化器对比 | PyTorch optim 文档；Ruder 博客 | 4 条曲线 |
| D65 | 2027-02-16 | W10 | 正则化与归一化 | Dropout、Weight Decay、BatchNorm、数据增强 | 对比有无 BN/Dropout 的效果 | d2l 7 章；PyTorch 文档 | 对比实验 |
| D66 | 2027-02-17 | W10 | CNN 直觉 | 卷积、池化、感受野、通道 | 手算一个卷积层的输出尺寸 | CS231n CNN 笔记 | 手算过程 |
| D67 | 2027-02-18 | W10 | CNN 实现 | 用 PyTorch 写 LeNet | FashionMNIST 训练 | PyTorch CNN 教程 | CNN 训练脚本 |
| D68 | 2027-02-19 | W10 | 迁移学习 | 预训练模型、冻结、微调 | 用 ResNet18 做小数据集分类 | PyTorch 迁移学习教程 | 微调脚本 |
| D69 | 2027-02-20 | W10 | 周六项目：图像分类 | 数据→模型→训练→评估→错误分析 | 报告 + 混淆矩阵 | 本周全部代码 | 项目报告 |
| D70 | 2027-02-21 | W10 | M2 验收 | 对照 M2 标准自检；补弱项 | 写 M2 总结 | 全部笔记 | M2 验收通过 |
| D71 | 2027-02-22 | W11 | 序列模型与 RNN | RNN 直觉、长依赖、梯度问题；为什么需要 attention | 画一张 RNN 按时间展开的图 | colah LSTM 博客；李宏毅 RNN 讲 | RNN 展开图 |
| D72 | 2027-02-23 | W11 | Attention 直觉 | Query/Key/Value；相似度；加权求和 | 手算 3 个 token 的 attention 权重 | Illustrated Transformer 前半 | 手算过程 |
| D73 | 2027-02-24 | W11 | Scaled Dot-Product Attention | 公式、缩放因子、softmax、mask | numpy 实现并通过数值测试 | Attention 论文 3.2 节 | attention.py |
| D74 | 2027-02-25 | W11 | Multi-Head Attention | 多头、拼接、线性投影、维度推导 | 实现 multi-head 并与单头对比 | Attention 论文 3.2.2 节 | multihead.py |
| D75 | 2027-02-26 | W11 | 位置编码、残差、LayerNorm | 为什么需要位置信息；正弦编码；残差与归一化 | 实现三种组件并接入模型 | Attention 论文 3.5 节；Pre-LN 论文（选） | 组件代码 |
| D76 | 2027-02-27 | W11 | 周六：论文精读（一） | 架构图、Encoder、Decoder、多头注意力；逐段读 | 画自己的 Transformer 架构图 | Attention Is All You Need | 架构图 |
| D77 | 2027-02-28 | W11 | 论文精读（二）+ M3 | 训练设置、结果、消融实验；一页纸总结 | 录 5 分钟讲解，检查自己是否真懂 | 论文 4-6 节 | M3 验收 + 录音 |
| D78 | 2027-03-01 | W12 | 组装 Transformer Block | Encoder/Decoder block 的代码结构 | 用 PyTorch 组装并跑通前向 | The Annotated Transformer | block.py |
| D79 | 2027-03-02 | W12 | Toy 任务训练 | 复制任务、排序任务或字符级语言模型 | 选一个任务训练，观察 loss | nanoGPT（只看模型定义） | 训练脚本 |
| D80 | 2027-03-03 | W12 | Tokenizer 与 BPE | 字符/词/BPE 的区别；手写简化 BPE | 训练一个自己的 tokenizer | minbpe 视频/代码（选） | tokenizer.py |
| D81 | 2027-03-04 | W12 | 字符级文本生成 | 小 Transformer + 采样 | 训练并生成一段文本 | nanoGPT | 生成样例 |
| D82 | 2027-03-05 | W12 | 训练调试与采样 | 过拟合小数据；temperature/top-k | 对比不同温度的生成效果 | 本周代码 | 对比表 |
| D83 | 2027-03-06 | W12 | 周六：整理与画图 | README、架构图、关键代码注释 | 画一张 Transformer 数据流图 | 本周代码 | 项目 README |
| D84 | 2027-03-07 | W12 | 周日：博客 | 写《图解 Transformer：从公式到代码》 | 发布到博客/知乎/掘金 | 全部笔记 | 博客发布 |
| D85 | 2027-03-08 | W13 | LLM 是什么 | 预训练、next token、GPT 系列演进、参数量 | 画一张 GPT 训练流程图 | Illustrated GPT-2；《大模型基础》第 1 章 | 流程图 |
| D86 | 2027-03-09 | W13 | API 与 Prompt | chat template、常用参数、结构化输出、prompt 基础 | 用硅基流动/DeepSeek 做 3 个 prompt 实验 | 硅基流动文档；DeepSeek 文档 | 3 组实验结果 |
| D87 | 2027-03-10 | W13 | 微调概念 | 全参微调 vs LoRA；数据格式；显存估算 | 跑通一个 LoRA demo（0.5B）或精读示例代码 | PEFT 文档；self-llm | 微调记录 |
| D88 | 2027-03-11 | W13 | RAG | 切分、embedding、向量库、检索、引用 | 搭一个文档问答 | llm-universe；Chroma 文档 | rag.py 可用 |
| D89 | 2027-03-12 | W13 | Agent | tool calling、ReAct 简化版、循环与终止条件 | 给助手加 2 个工具 | ReAct 论文（选）；API 文档 | agent.py |
| D90 | 2027-03-13 | W13 | 周六：结课项目 | 整合 RAG + 工具 + 简单界面；写文档 | demo + README | 本周代码 | 项目可演示 |
| D91 | 2027-03-14 | W13 | 复盘 + M4 | 对照 M4 标准；规划下一个 90 天 | 写结课总结与下一步路线 | 全部笔记 | M4 验收通过 |
| D92 | 2027-03-15 | W14 | 项目立项与环境 | 明确目标：自然语言→SQL 并在 PostgreSQL 上执行；定义验收指标（执行准确率、有效 SQL 率、P95 延迟、单次成本）；用 Docker 起 PostgreSQL 并导入示例库 | 写项目 README 初稿 + 验收指标表；准备 10 条测试问题 | PostgreSQL Docker 镜像；Chinook 示例库 | 数据库可连接，10 条测试问题 |
| D93 | 2027-03-16 | W14 | Schema 抽取与表示 | 从 information_schema 抽取表/列/类型/主外键/注释；生成紧凑 schema 描述；处理大 schema 的裁剪 | 写 schema_extractor.py，输出 JSON 与文本两种格式 | PostgreSQL information_schema；SQLGlot | schema.json + 预览 |
| D94 | 2027-03-17 | W14 | Baseline SQL 生成 | Prompt 设计（schema + 问题 + 输出格式）；few-shot 示例选择；只读约束；生成 SQL 并执行 | 在 30 条问题上跑 baseline，记录执行准确率 | 硅基流动/DeepSeek API；SQLGlot | baseline 结果表 |
| D95 | 2027-03-18 | W14 | 执行反馈自修复 | 捕获语法错误/执行错误/空结果；把错误信息回填给模型重写；最多重试 2 次；加 LIMIT、超时、只读账号 | 实现 repair loop，对比修复前后准确率 | PostgreSQL EXPLAIN；SQLGlot | repair 模块 + 提升数据 |
| D96 | 2027-03-19 | W14 | Schema 检索与上下文优化 | 按问题检索相关表/列（关键词或 embedding）；只把相关 schema 放进 prompt；对比 token 成本 | 实现检索，比较全量 schema 与检索 schema 的准确率和成本 | Chroma；DIN-SQL（schema linking 部分） | 对比表 |
| D97 | 2027-03-20 | W14 | 周六：评测与错误分析 | 测试集扩到 50 题；按错误类型分类（选错表/漏 join/聚合错/语法错）；计算执行准确率、有效 SQL 率、延迟、成本 | 写 eval.py + 错误分析报告 | BIRD 指标定义；RAGAS | 评测报告 |
| D98 | 2027-03-21 | W14 | 周日：文档与 Demo | CLI 或 Streamlit demo；README（架构图/快速开始/指标）；技术博客 | 录 2 分钟 demo；发布博客 | Streamlit | 项目一完成 |
| D99 | 2027-03-22 | W15 | Agent 架构设计 | 任务定义（数据分析助手：查库 + 查文档 + 计算）；工具清单；ReAct 循环；终止条件；预算（步数/token/时间） | 画架构图与状态机 | ReAct 论文；Anthropic《Building Effective Agents》 | 设计文档 |
| D100 | 2027-03-23 | W15 | 工具层 | 工具 schema（name/description/parameters）；参数校验；超时与重试；权限（只读 SQL、文件白名单） | 实现 4 个工具：sql_query、search_docs、calculator、finish；写单测 | OpenAI Function Calling；Pydantic | tools.py + 单测 |
| D101 | 2027-03-24 | W15 | ReAct 主循环 | Thought/Action/Observation；解析模型输出；调用工具；最大步数；错误恢复 | 不用框架手写 agent loop，跑通 3 个任务 | ReAct 论文 | agent.py |
| D102 | 2027-03-25 | W15 | 记忆与轨迹 | 会话历史管理；工具结果截断/摘要；trace 记录（每步 token/耗时）；失败重放 | 加 trace 日志，复现一次失败并定位 | 自己的代码 | trace 文件 + 分析 |
| D103 | 2027-03-26 | W15 | Agent 评估 | 10 个任务 golden set（含 3 个多步任务）；指标：成功率/平均步数/成本/延迟；与直接问模型对比 | 跑评测并填表 | RAGAS 或 DeepEval（选） | 评测报告 |
| D104 | 2027-03-27 | W15 | 周六：整合 Text-to-SQL + RAG | 把 SQL Agent 作为工具接入；加文档 RAG；做“上传文档→提问→查库→回答”的完整流程 | 端到端 demo 跑通 | 项目一代码；llm-universe | 整合 demo |
| D105 | 2027-03-28 | W15 | 周日：作品集与 M5 | README、架构图、演示视频；简历项目描述（STAR + 指标）；对照 M5 验收；制定下一个 90 天计划 | 发布作品集；写复盘 | — | M5 验收 + 作品集 |

### 资料清单

| 类型 | 名称 | 链接 | 用途 | 周 | 优先级 |
|:--|:--|:--|:--|:--|:--|
| 课程 | [廖雪峰 Python 教程](https://liaoxuefeng.com/books/python/) | https://liaoxuefeng.com/books/python/ | 中文 Python 入门，W1-W2 主线 | W1-W2 | 必学 |
| 课程 | [CS50P（哈佛 Python 课）](https://cs50.harvard.edu/python/) | https://cs50.harvard.edu/python/ | 英文但讲得极细，选看 Week 0-4 | W1-W2 | 选学 |
| 代码 | [Python-100-Days](https://github.com/jackfrued/Python-100-Days) | https://github.com/jackfrued/Python-100-Days | 中文练习题库，按天做 | W1-W2 | 必做 |
| 文档 | [Python 官方 Tutorial](https://docs.python.org/3/tutorial/) | https://docs.python.org/3/tutorial/ | 语法查漏补缺 | W1-W2 | 参考 |
| 课程 | [3Blue1Brown 线性代数](https://space.bilibili.com/88461692) | https://space.bilibili.com/88461692 | 线代直觉，W4 每天 20 分钟 | W4 | 必学 |
| 课程 | [3Blue1Brown 微积分](https://space.bilibili.com/88461692) | https://space.bilibili.com/88461692 | 导数/链式法则直觉 | W4 | 必学 |
| 课程 | [3Blue1Brown 神经网络](https://space.bilibili.com/88461692) | https://space.bilibili.com/88461692 | 反向传播直觉 | W7 | 必学 |
| 课程 | [李宏毅机器学习 2023（中文）](https://github.com/datawhalechina/leedl-tutorial) | https://github.com/datawhalechina/leedl-tutorial | 中文 ML 主线课，W5-W6 | W5-W6 | 必学 |
| 课程 | [吴恩达 Machine Learning 专项](https://www.coursera.org/specializations/machine-learning-introduction) | https://www.coursera.org/specializations/machine-learning-introduction | 英文系统课，选看 | W5-W6 | 选学 |
| 课程 | [吴恩达 Deep Learning 专项](https://www.coursera.org/specializations/deep-learning) | https://www.coursera.org/specializations/deep-learning | 深度学习系统课，选看 | W7-W10 | 选学 |
| 课程 | [李沐《动手学深度学习》](https://space.bilibili.com/1567748478) | https://space.bilibili.com/1567748478 | 中文视频课，配合 d2l | W7-W10 | 选学 |
| 课程 | [小土堆 PyTorch 教程](https://search.bilibili.com/all?keyword=%E5%B0%8F%E5%9C%9F%E5%A0%86%20pytorch) | https://search.bilibili.com/all?keyword=%E5%B0%8F%E5%9C%9F%E5%A0%86%20pytorch | 中文 PyTorch 入门，W9 首选 | W9 | 必学 |
| 课程 | [CS231n（CNN）](https://cs231n.github.io/) | https://cs231n.github.io/ | CNN 讲义，W10 选读 | W10 | 选学 |
| 课程 | [CS224N（NLP）](https://cs224n.stanford.edu/) | https://cs224n.stanford.edu/ | NLP/Transformer 系统课，W11 选看 | W11 | 选学 |
| 课程 | [PyTorch 官方 Tutorials](https://pytorch.org/tutorials/) | https://pytorch.org/tutorials/ | W9-W10 主线 | W9-W10 | 必学 |
| 课程 | [Kaggle Learn](https://www.kaggle.com/learn) | https://www.kaggle.com/learn | 短小实战课，W3/W6 | W3/W6 | 选学 |
| 书籍 | 《Python编程：从入门到实践》 | — | 零基础 Python 教材，可替代廖雪峰 | W1-W2 | 选读 |
| 书籍 | 《深度学习入门：基于Python的理论与实现》 | — | W7 反向传播主线，代码全手写 | W7 | 必读 |
| 书籍 | [《动手学深度学习》(d2l)](https://zh.d2l.ai/) | https://zh.d2l.ai/ | DL 参考书，按章节选读 | W7-W10 | 参考 |
| 书籍 | 《机器学习》周志华（西瓜书） | — | ML 理论参考，不必通读 | W5-W6 | 参考 |
| 书籍 | 《统计学习方法》李航 | — | 公式推导参考 | W5-W6 | 参考 |
| 书籍 | [《Build a Large Language Model (From Scratch)》](https://github.com/rasbt/LLMs-from-scratch) | https://github.com/rasbt/LLMs-from-scratch | W12-W13 选读 | W12-W13 | 选读 |
| 书籍 | [《大模型基础》赵鑫等](https://llmbook-zh.github.io/) | https://llmbook-zh.github.io/ | LLM 概念参考 | W13 | 参考 |
| 文档 | [NumPy 官方 Beginner Guide](https://numpy.org/doc/stable/user/absolute_beginners.html) | https://numpy.org/doc/stable/user/absolute_beginners.html | W3 主线 | W3 | 必学 |
| 文档 | [Pandas 10 Minutes](https://pandas.pydata.org/docs/user_guide/10min.html) | https://pandas.pydata.org/docs/user_guide/10min.html | Pandas 快速入门 | W3 | 必学 |
| 文档 | [Matplotlib 官方教程](https://matplotlib.org/stable/tutorials/index.html) | https://matplotlib.org/stable/tutorials/index.html | 画图基础 | W3 | 参考 |
| 文档 | [scikit-learn 官方文档](https://scikit-learn.org/stable/) | https://scikit-learn.org/stable/ | W5-W6 模型与评估 | W5-W6 | 必学 |
| 文档 | [Python Tutor](https://pythontutor.com/) | https://pythontutor.com/ | 可视化代码执行，理解引用/循环 | W1-W2 | 工具 |
| 文档 | [Jupyter 官方](https://jupyter.org/) | https://jupyter.org/ | Notebook 环境 | W3 | 工具 |
| 文档 | [Google Colab](https://colab.research.google.com/) | https://colab.research.google.com/ | 免费 GPU（可选） | W9+ | 工具 |
| 博客 | [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) | https://jalammar.github.io/illustrated-transformer/ | W11 最佳图解 | W11 | 必读 |
| 博客 | [The Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/) | https://jalammar.github.io/illustrated-gpt2/ | W13 GPT 结构 | W13 | 必读 |
| 博客 | [The Annotated Transformer](http://nlp.seas.harvard.edu/annotated-transformer/) | http://nlp.seas.harvard.edu/annotated-transformer/ | W12 代码逐行讲解 | W12 | 必读 |
| 博客 | [Ruder: Gradient Descent 综述](https://ruder.io/optimizing-gradient-descent/) | https://ruder.io/optimizing-gradient-descent/ | 优化器对比 | W5/W10 | 必读 |
| 博客 | [colah: Understanding LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) | https://colah.github.io/posts/2015-08-Understanding-LSTMs/ | RNN 直觉 | W11 | 选读 |
| 博客 | [Karpathy 博客](https://karpathy.github.io/) | https://karpathy.github.io/ | 反向传播/训练技巧 | W7 | 选读 |
| 论文 | [A Few Useful Things to Know About ML](https://homes.cs.washington.edu/~pedrod/papers/cacm12.pdf) | https://homes.cs.washington.edu/~pedrod/papers/cacm12.pdf | 第一篇论文，ML 经验法则 | W6 | 必读 |
| 论文 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | https://arxiv.org/abs/1706.03762 | W11 精读，核心 | W11 | 必读 |
| 论文 | [Deep Learning (LeCun/Bengio/Hinton)](https://www.nature.com/articles/nature14539) | https://www.nature.com/articles/nature14539 | DL 全景综述 | W10 | 选读 |
| 论文 | [AlexNet](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) | https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html | CNN 里程碑，选读 | W10 | 选读 |
| 论文 | [RAG](https://arxiv.org/abs/2005.11401) | https://arxiv.org/abs/2005.11401 | 检索增强生成 | W13 | 选读 |
| 论文 | [ReAct](https://arxiv.org/abs/2210.03629) | https://arxiv.org/abs/2210.03629 | Agent 循环范式 | W13 | 选读 |
| 代码 | [Kaggle Titanic](https://www.kaggle.com/c/titanic) | https://www.kaggle.com/c/titanic | W6 项目数据集 | W6 | 必做 |
| 代码 | [PyTorch Quickstart](https://pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html) | https://pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html | W9 第一个训练脚本 | W9 | 必学 |
| 代码 | [PyTorch DataLoader 教程](https://pytorch.org/tutorials/beginner/basics/data_tutorial.html) | https://pytorch.org/tutorials/beginner/basics/data_tutorial.html | W9 数据加载 | W9 | 必学 |
| 代码 | [pytest 文档](https://docs.pytest.org/en/stable/) | https://docs.pytest.org/en/stable/ | W2 单元测试 | W2 | 参考 |
| 工具 | [硅基流动](https://docs.siliconflow.cn/) | https://docs.siliconflow.cn/ | 便宜 LLM API，W13 用 | W13 | 必备 |
| 工具 | [DeepSeek 开放平台](https://platform.deepseek.com/) | https://platform.deepseek.com/ | LLM API | W13 | 必备 |
| 代码 | [datawhale llm-universe](https://github.com/datawhalechina/llm-universe) | https://github.com/datawhalechina/llm-universe | 中文 RAG 教程 | W13 | 必学 |
| 代码 | [datawhale self-llm](https://github.com/datawhalechina/self-llm) | https://github.com/datawhalechina/self-llm | LoRA 微调示例 | W13 | 选学 |
| 代码 | [Chroma 文档](https://docs.trychroma.com/) | https://docs.trychroma.com/ | 向量库，W13 RAG | W13 | 参考 |
| 代码 | [HuggingFace PEFT](https://huggingface.co/docs/peft/index) | https://huggingface.co/docs/peft/index | LoRA 文档（国内用 hf-mirror） | W13 | 参考 |
| 代码 | [datawhale happy-llm](https://github.com/datawhalechina/happy-llm) | https://github.com/datawhalechina/happy-llm | 从零构建 LLM，W12 选读 | W12 | 选读 |
| 工具 | [PostgreSQL Docker 镜像](https://hub.docker.com/_/postgres) | https://hub.docker.com/_/postgres | W14 起本地数据库 | W14 | 必备 |
| 代码 | [Chinook 示例库](https://github.com/lerocha/chinook-database) | https://github.com/lerocha/chinook-database | Text-to-SQL 项目数据集（多表/外键） | W14 | 必做 |
| 文档 | [PostgreSQL 示例库教程（dvdrental）](https://www.postgresqltutorial.com/postgresql-getting-started/postgresql-sample-database/) | https://www.postgresqltutorial.com/postgresql-getting-started/postgresql-sample-database/ | 另一套练习库 | W14 | 选学 |
| 文档 | [PostgreSQL information_schema](https://www.postgresql.org/docs/current/information-schema.html) | https://www.postgresql.org/docs/current/information-schema.html | 抽取表/列/约束元数据 | W14 | 必读 |
| 文档 | [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/current/sql-explain.html) | https://www.postgresql.org/docs/current/sql-explain.html | 执行计划与查询校验 | W14 | 参考 |
| 代码 | [SQLGlot](https://github.com/tobymao/sqlglot) | https://github.com/tobymao/sqlglot | SQL 解析、格式化、方言转换 | W14 | 必学 |
| 代码 | [Spider 数据集](https://yale-lily.github.io/spider) | https://yale-lily.github.io/spider | Text-to-SQL 经典基准 | W14 | 选读 |
| 代码 | [BIRD 基准](https://bird-bench.github.io/) | https://bird-bench.github.io/ | Text-to-SQL 大规模基准与指标定义 | W14 | 必读 |
| 论文 | [DIN-SQL](https://arxiv.org/abs/2304.11015) | https://arxiv.org/abs/2304.11015 | 分解式 prompt 与 schema linking | W14 | 必读 |
| 代码 | [RAGAS](https://docs.ragas.io/) | https://docs.ragas.io/ | RAG/Agent 评测指标 | W14-W15 | 必学 |
| 工具 | [Streamlit](https://streamlit.io/) | https://streamlit.io/ | 10 分钟做一个 demo 界面 | W14 | 选学 |
| 论文 | [ReAct](https://arxiv.org/abs/2210.03629) | https://arxiv.org/abs/2210.03629 | Agent 循环范式，W15 主线 | W15 | 必读 |
| 文档 | [Anthropic: Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) | https://www.anthropic.com/research/building-effective-agents | Agent 设计模式与反模式 | W15 | 必读 |
| 文档 | [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling) | https://platform.openai.com/docs/guides/function-calling | 工具 schema 与调用格式 | W15 | 必读 |
| 文档 | [Pydantic 文档](https://docs.pydantic.dev/latest/) | https://docs.pydantic.dev/latest/ | 工具参数校验 | W15 | 参考 |

### 说明

- 第 8 周是缓冲周，正好覆盖除夕到初二：只复习，不讲新内容。
- 如果你某周实际用时超过计划 30%，不要赶进度，顺延一周，总周期可拉长到 16-17 周。
- 每周末的产出必须能运行；跑不起来就先修，不要进入下一周。
- 学完这 105 天，再进入 LLM 工程 / AI Infra 方向；不要提前跳。

---

## 附录：仓库结构

```
ai-infra-90days/
├── README.md                     # 本文件（计划正文）
├── docs/
│   ├── AI基础与项目105天计划.xlsx   # 每日计划表 + 资料清单 + 打卡表
│   └── plan.md                   # 计划 Markdown 备份
├── assignments/
│   ├── README.md                 # 大作业总览与提交说明
│   ├── month1/                   # Python + 数学
│   ├── month2/                   # 机器学习 + 神经网络
│   ├── month3/                   # PyTorch + Transformer + LLM
│   └── final/                    # Text-to-SQL + Agent
├── Python/                       # 日常练习
└── work/                         # 你的每日代码（建议按 D01、D02 分目录）
```

## 资料说明

- 所有资料链接在 `docs/AI基础与项目105天计划.xlsx` 的「资料清单」页，共 68 条，标注了类型、用途、对应周、优先级和预计耗时。
- 国内访问 HuggingFace 可用 `hf-mirror.com`；YouTube 课程可在 B 站找搬运。
