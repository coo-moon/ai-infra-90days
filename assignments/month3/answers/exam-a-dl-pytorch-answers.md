# 第 3 月 · 理论卷 A（深度学习与 PyTorch）参考答案

## 一、单项选择题（每题 2 分）

1. **C** — `2×3×4 = 24`
2. **B** — `view` 要求连续内存；`reshape` 不满足时会复制。
3. **B** — 叶子张量的 `.grad`。
4. **B** — PyTorch 默认累加梯度。
5. **B** — `CrossEntropyLoss` 接收 logits，内部做 log_softmax。
6. **A** — `__init__` 定义层，`forward` 定义计算。
7. **B**
8. **B** — `(32 + 2×1 - 3)/1 + 1 = 32`
9. **B** — 32/2 = 16。
10. **B**
11. **B**
12. **C**
13. **B**
14. **B**
15. **A**

## 二、填空题（每题 2 分）

16. `torch.Size([2, 3])`
17. `(W - F + 2P) / S + 1`
18. `16×16`
19. `LogSoftmax` + `NLLLoss`（或 softmax + 交叉熵）
20. `optimizer.step()`；`optimizer.zero_grad()`
21. 所有可训练参数的迭代器
22. 推理/评估时关闭梯度计算，减少显存和计算
23. 遍历整个训练集一次；处理一个 batch 的一次前向+反向+更新
24. `running_mean` 和 `running_var`
25. 按训练进度调整学习率（warmup/衰减等）

## 三、判断题（每题 2 分）

26. **T**
27. **T**
28. **F** — 默认在 CPU，需要 `.to(device)`。
29. **F** — 需要类别索引（0..C-1），不是 one-hot。
30. **T** — 更灵活、跨环境更稳。

## 四、代码与简答题（每题 10 分）

31. 参考：
```python
model.train()
for epoch in range(num_epochs):
    for x, y in train_loader:
        x, y = x.to(device), y.to(device)

        optimizer.zero_grad()      # 清上一轮梯度
        logits = model(x)          # 前向
        loss = criterion(logits, y)
        loss.backward()            # 反向
        optimizer.step()           # 更新参数
```
顺序 6 分（zero_grad 位置可放前向前后，但必须在 backward 前），设备转移 2 分，训练模式 2 分。

32.
```
Conv1: (28 + 2 - 3)/1 + 1 = 28 → 8×28×28
Pool1: 14×14
Conv2: (14 + 2 - 3)/1 + 1 = 14 → 16×14×14
Pool2: 7×7
Flatten: 16×7×7 = 784
Linear 输入: 784

Conv1 参数: 1×8×3×3 + 8 = 80
Conv2 参数: 8×16×3×3 + 16 = 1168
卷积层总参数: 1248
```
每空 2 分，参数 2 分。

33. `train()`：Dropout 开启、BN 用当前 batch 统计并更新滑动平均；`eval()`：Dropout 关闭、BN 用滑动平均统计量。
    评估时忘记 `eval()`：Dropout 仍随机丢弃神经元，BN 用 batch 统计，导致预测不稳定、指标偏低/波动大，且与部署时行为不一致。
    评分：两种模式各 3 分，后果与原因 4 分。

34. 典型**过拟合**（高方差）。
    缓解：1) 早停（用验证集选 epoch）；2) 增加数据/数据增强；3) L2/weight decay、Dropout；4) 减小模型容量；5) 特征选择/降维。
    评分：判断 3 分，三种方法各 2 分，展开说明 1 分。

## 成绩记录

| 项目 | 满分 | 得分 |
|:--|:--:|:--:|
| 单选 | 30 | |
| 填空 | 20 | |
| 判断 | 10 | |
| 代码/简答 | 40 | |
| **合计** | **100** | |
