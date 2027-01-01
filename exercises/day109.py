# -*- coding: utf-8 -*-
# ============================================================
# D109 / 119  |  2027-04-05 周一  |  W16  |  P6 面试冲刺
# 主题：LLM 八股
# ============================================================
#
# 目标
# ----
# 用代码实现 LLM 面试八股里的 4 个核心机制：softmax、attention、KV cache 模拟、token 成本。
#
# 知识点
# ------
# - tokenizer、attention、KV cache、位置编码、RAG、Agent、LoRA、评估、成本、安全
#
# 练习 / 输出
# ----------
# - 整理 80 问答案
# - 每个答案控制在 3 句话内
# - 录音自述
#
# 题目
# ----
# 1. 实现 softmax 和 scaled dot-product attention，断言概率和/输出 shape。
# 2. 用字典模拟 KV cache，验证追加 token 后只计算新 token 的 attention。
# 3. 写 token_cost(prompt_tokens, completion_tokens, price) 并算 3 个例子。
#
# 验收标准
# --------
# - 4 个函数通过 assert
# - KV cache 逻辑正确
# - 成本计算有例子
#
# 提示
# ----
# 先做题；不会的再查资料，做完再总结。
# 写完后运行：python exercises/day109.py
#
# TODO: 在下面写你的代码
