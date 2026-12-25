# 大作业总览

> 每月一个大作业：理论月做考卷，项目月做可验收的项目。
> 所有试卷满分 100，**80 分及格**；不及格先补知识点，一周后补考。

## 目录

| 月份 | 覆盖 | 理论卷 | 项目 | 答案 |
|:--|:--|:--|:--|:--|
| 第 1 月 | W1-W4 | [Python](month1/exam-a-python.md) / [数学](month1/exam-b-math.md) | [命令行单词本](month1/project-cli-wordbook.md) | [Python 答案](month1/answers/exam-a-python-answers.md) / [数学答案](month1/answers/exam-b-math-answers.md) |
| 第 2 月 | W5-W8 | [机器学习](month2/exam-a-ml.md) / [神经网络](month2/exam-b-nn.md) | [泰坦尼克 Pipeline](month2/project-titanic.md) | [ML 答案](month2/answers/exam-a-ml-answers.md) / [NN 答案](month2/answers/exam-b-nn-answers.md) |
| 第 3 月 | W9-W13 | [深度学习](month3/exam-a-dl-pytorch.md) / [Transformer/LLM](month3/exam-b-transformer-llm.md) / [LLM 工程化](month3/exam-c-llm-engineering.md) | [mini Transformer + RAG](month3/project-mini-transformer-rag.md) | [DL 答案](month3/answers/exam-a-dl-pytorch-answers.md) / [LLM 答案](month3/answers/exam-b-transformer-llm-answers.md) / [工程化答案](month3/answers/exam-c-llm-engineering-answers.md) |
| 项目周 | W14-W15 | — | [Text-to-SQL Agent](final/project-text2sql-agent.md) / [ReAct Agent](final/project-agent-system.md) | — |
| 面试周 | W16-W17 | [基础题库 80 问 + 3 个系统设计](final/interview-prep.md) / [Agent 专项 62 问](final/agent-interview-qa.md) | 简历、投递表、4 轮模拟面试 | — |

## 考试规则

1. **闭卷**：不查资料、不问 AI，限时完成。
2. 先做完再对答案；对答案时把错题对应的知识点写进 `work/notes/mistakes.md`。
3. 60-79 分：补错题后可申请一次补考；<60 分：该月内容重学一周。
4. 编程/项目题必须**自己写**，可以查官方文档，但不能复制完整实现。

## 项目提交规则

1. 代码放在 `work/<project-name>/`，不要放进 `assignments/`。
2. 每个项目必须有：源码、`tests/`、`README.md`、运行命令。
3. 按项目文档里的「测试用例表」逐项自测，把结果勾在表格里（可复制到自己的 README）。
4. 提交前跑一遍：
   ```bash
   pytest -q
   ```
   测试不通过 = 项目未完成。

## 评分记录

建议每个项目结束后在 `work/score.md` 记录：

| 日期 | 作业 | 得分 | 主要失分点 | 下一步 |
|:--|:--|:--:|:--|:--|
| | | | | |

## 项目与知识点的对应

| 项目 | 主要考察 |
|:--|:--|
| 命令行单词本 | Python 语法、文件 IO、异常、数据结构、pytest |
| 泰坦尼克 Pipeline | 数据划分、特征工程、Pipeline、模型评估、防泄漏 |
| mini Transformer | 张量形状、注意力、因果 mask、训练循环、生成 |
| RAG | 切分、embedding、检索、引用、评测、拒答 |
| Text-to-SQL | schema 理解、SQL 生成、执行反馈、安全、评测 |
| ReAct Agent | 控制循环、工具抽象、预算、错误恢复、trace |
