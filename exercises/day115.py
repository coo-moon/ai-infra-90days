# -*- coding: utf-8 -*-
# ============================================================
# D115 / 119  |  2027-04-11 周日  |  W17  |  P6 面试冲刺
# 主题：Agent 运行机制：ReAct / 工具 / 记忆
# ============================================================
#
# 目标
# ----
# 实现一个 fake-LLM 的 ReAct loop，包含 max_steps、预算、重试和 checkpoint。
#
# 知识点
# ------
# - ReAct loop、workflow vs agent、tool registry + JSON Schema、function calling、短期/摘要/长期记忆、state/checkpoint、重试/超时/预算、fallback、HITL、MCP、multi-agent 边界
#
# 练习 / 输出
# ----------
# - 手画 agent loop
# - 对着自己的代码讲 5 个失败模式
#
# 题目
# ----
# 1. 定义 fake LLM，按脚本返回 Thought/Action。
# 2. 实现 loop：解析、调用工具、记录 Observation、步数/token 预算、重试。
# 3. 跑 2 个任务（1 个多步、1 个超预算），断言结果。
#
# 验收标准
# --------
# - ReAct loop 跑通
# - 预算/重试生效
# - 2 个测试通过
#
# 提示
# ----
# 先做题；不会的再查资料，做完再总结。
# 写完后运行：python exercises/day115.py
#
# TODO: 在下面写你的代码
