# 第 3 月大作业 · 理论卷 B：Transformer 与大模型

> 范围：W11-W13（Attention、Transformer、Tokenizer、GPT、解码、LoRA、RAG）
> 满分 100 分｜建议 90 分钟｜闭卷；公式题要求写清维度
> 答案：[exam-b-transformer-llm-answers.md](answers/exam-b-transformer-llm-answers.md)

## 一、单项选择题（15 题，每题 2 分，共 30 分）

1. Tokenizer 的主要作用是？
   A. 训练模型　B. 把文本切成 token 并映射为整数 ID
   C. 计算 attention　D. 存储模型权重

2. BPE 属于哪类分词方法？
   A. 字符级　B. 词级　C. 子词级　D. 句子级

3. Embedding 层的作用是？
   A. 把 token ID 映射为可学习的向量
   B. 归一化输入
   C. 计算损失
   D. 生成位置编码

4. Transformer 需要位置编码的原因是？
   A. 参数量不够
   B. 自注意力本身不包含顺序信息
   C. 防止过拟合
   D. 加速训练

5. Attention 中的 Q、K、V 来自？
   A. 三个独立的输入序列
   B. 同一个输入经过三个不同的线性变换
   C. 随机初始化
   D. 上一层输出直接复制

6. Scaled dot-product attention 中除以 `√d_k` 的主要目的是？
   A. 增加参数量
   B. 防止点积过大导致 softmax 饱和、梯度变小
   C. 归一化输出到 0-1
   D. 减少头数

7. 多头注意力（Multi-Head）的主要作用是？
   A. 增加序列长度
   B. 让不同头在不同子空间学习不同的关系
   C. 替代前馈网络
   D. 减少计算量

8. Decoder 中的 causal mask 作用是？
   A. 防止看到未来 token
   B. 加速计算
   C. 增加 dropout
   D. 归一化 attention 权重

9. 残差连接（Residual Connection）的主要作用是？
   A. 增加非线性
   B. 缓解深层网络的梯度消失，让信息直通
   C. 减少参数量
   D. 替代 LayerNorm

10. LayerNorm 通常沿哪个维度归一化？
    A. batch 维　B. 序列长度维　C. 特征维（每个 token 内部）　D. 通道维

11. Transformer 中 FFN（前馈网络）的作用是？
    A. 只做线性映射
    B. 升维→非线性→降维，增加表达能力
    C. 计算 attention
    D. 存储位置编码

12. GPT 系列模型的结构是？
    A. Encoder-only　B. Decoder-only　C. Encoder-Decoder　D. CNN

13. GPT 预训练的目标是？
    A. 掩码语言模型（完形填空）
    B. 根据前文预测下一个 token
    C. 对比学习
    D. 图像分类

14. 提高采样温度（temperature）通常会让输出？
    A. 更确定　B. 更随机/多样　C. 更长　D. 更短

15. Top-p（nucleus）采样的做法是？
    A. 只保留概率最高的固定 k 个 token
    B. 保留累计概率达到 p 的最小 token 集合
    C. 随机删除 token
    D. 把概率全部设为相等

## 二、填空题（10 题，每题 2 分，共 20 分）

16. Scaled dot-product attention 的公式是 `Attention(Q,K,V) = ________`。

17. 多头注意力的多个头拼接后，还需要经过一个 `________` 得到输出。

18. 自注意力的时间复杂度（序列长度 n、维度 d）是 `________`。

19. BPE 的英文全称是 `________`。

20. GPT 的预训练目标可以概括为 `________`。

21. 语言模型的困惑度（perplexity）与交叉熵损失的关系是 `________`。

22. LoRA 把权重更新分解为两个低秩矩阵的乘积，即 `ΔW = ________`。

23. RAG 的三个阶段是 `________`、`________`、`________`。

24. 两个向量的余弦相似度公式是 `________`。

25. KV cache 的作用是 `________`。

## 三、判断题（5 题，每题 2 分，共 10 分）

26. Transformer 可以并行处理整个序列，而不像 RNN 必须按时间步串行。（　）

27. LayerNorm 是沿着特征维度做归一化，与 batch 大小无关。（　）

28. 位置编码只能是固定的正弦函数，不能是可学习参数。（　）

29. 当 temperature 趋近 0 时，采样近似于贪心解码。（　）

30. 使用 RAG 可以完全消除大模型的幻觉。（　）

## 四、计算题（4 题，每题 5 分，共 20 分）

31. 设 `d_model = 512`，`h = 8`。求每个注意力头的维度 `d_k`，以及 Q/K/V 三个投影矩阵合计的参数量（忽略偏置）。

32. 一个 7B 模型：层数 `L=32`，注意力头数 `H=32`，每头维度 `d_head=128`，序列长度 `2048`，batch=1，FP16（2 字节）。
    估算 KV cache 的大小（GB，按 1 GB = 1024³ 字节）。

33. 设 `d_model = 768`，`h = 12`。求每个头的维度；多头拼接后的向量维度是多少？

34. 某语言模型在测试集上的平均交叉熵损失为 `2.0`（自然对数）。求困惑度（保留 2 位小数）。

## 五、简答题（4 题，每题 5 分，共 20 分）

35. 为什么 Transformer 比 RNN 更容易并行训练？这带来了什么代价？

36. 残差连接 + LayerNorm（Pre-LN）为什么能让深层 Transformer 训练更稳定？

37. 画出/描述 RAG 的完整流程，并指出三个最常见的失败点。

38. 评估一个 RAG 系统时，检索侧和生成侧各应看哪些指标？各举两个。

---

## 评分说明

- 公式题：公式正确 3 分，维度/单位 2 分。
- 简答题按关键词给分。
- **低于 80 分：重读 Attention 论文第 3 节 + Illustrated Transformer，一周后补考。**
