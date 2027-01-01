# -*- coding: utf-8 -*-
# ============================================================
# D113 / 119  |  2027-04-09 周五  |  W17  |  P6 面试冲刺
# 主题：Agent 岗位全景与项目叙事
# ============================================================
#
# 目标
# ----
# 定义 4 个 Agent 工具的 JSON Schema，并实现 tool registry 和参数校验。
#
# 知识点
# ------
# - 对照 Agent JD 过一遍技能地图：LLM API/Prompt、RAG、工具调用、记忆、状态/检查点、预算、评测、Trace、MCP、部署
# - 把 Text-to-SQL 与 ReAct 两个项目各写成 6 条 STAR bullet
# - 准备 1 分钟/3 分钟自我介绍
#
# 练习 / 输出
# ----------
# - 录音 3 分钟
# - 找朋友挑刺
# - 把“为什么从 DB 转 LLM 应用”压成 3 句话
#
# 题目
# ----
# 1. 为 sql_query、search_docs、calculator、finish 写 JSON Schema。
# 2. 实现 ToolRegistry.register/validate/call，非法参数抛清晰错误。
# 3. 写 4 条合法/非法参数测试。
#
# 验收标准
# --------
# - 4 个 schema
# - registry 可调用
# - 非法参数被拒绝
#
# 提示
# ----
# 先做题；不会的再查资料，做完再总结。
# 写完后运行：python exercises/day113.py
#
# TODO: 在下面写你的代码
