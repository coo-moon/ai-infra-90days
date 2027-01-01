# -*- coding: utf-8 -*-
# ============================================================
# D76 / 119  |  2027-03-03 周三  |  W11  |  P3 Transformer
# 主题：周六：论文精读（一）
# ============================================================
#
# 目标
# ----
# 实现 Transformer Encoder Block 最小前向，作为论文精读的代码验证。
#
# 知识点
# ------
# - 架构图、Encoder、Decoder、多头注意力
# - 逐段读
#
# 练习 / 输出
# ----------
# - 画自己的 Transformer 架构图
#
# 题目
# ----
# 1. 用 PyTorch 实现 multi-head attention + FFN + residual + LayerNorm 的 Encoder Block。
# 2. 随机输入 (batch=2, seq=5, d_model=8)，断言输出 shape 不变。
# 3. 在注释里画/写数据流：Q/K/V → attention → concat → FFN。
#
# 验收标准
# --------
# - Block 前向通过
# - shape 断言正确
# - 数据流注释
#
# 提示
# ----
# 先做题；不会的再查资料，做完再总结。
# 写完后运行：python exercises/day076.py
#
# TODO: 在下面写你的代码
