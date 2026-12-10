# 第 3 月大作业 · 理论卷 A：深度学习与 PyTorch

> 范围：W9-W10（张量、autograd、训练循环、CNN、正则化、迁移学习）
> 满分 100 分｜建议 75 分钟｜闭卷
> 答案：[exam-a-dl-pytorch-answers.md](answers/exam-a-dl-pytorch-answers.md)

## 一、单项选择题（15 题，每题 2 分，共 30 分）

1. 张量 `x = torch.zeros(2, 3, 4)` 的元素总数是？
   A. 9　B. 12　C. 24　D. 32

2. `view()` 与 `reshape()` 的主要区别是？
   A. 完全一样
   B. `view()` 要求内存连续，`reshape()` 必要时会复制
   C. `reshape()` 只能用于二维
   D. `view()` 会修改原张量

3. 调用 `loss.backward()` 之后，叶子张量的梯度保存在？
   A. `tensor.data`　B. `tensor.grad`　C. `tensor.grad_fn`　D. `tensor.backward`

4. 每个训练 step 调用 `optimizer.zero_grad()` 的原因是？
   A. 清空模型参数　B. 清空上一轮累积的梯度　C. 重置学习率　D. 释放显存

5. `nn.CrossEntropyLoss()` 的输入应该是？
   A. 概率　B. logits（未过 softmax）　C. one-hot 标签　D. 整数标签

6. 自定义网络时必须实现 `nn.Module` 的哪个方法？
   A. `__init__` 和 `forward`　B. 只有 `__call__`　C. `backward`　D. `train`

7. `DataLoader` 的主要作用是？
   A. 定义模型　B. 批量加载、打乱、并行取数　C. 计算损失　D. 保存模型

8. 输入 32×32，卷积核 3×3，padding=1，stride=1，输出尺寸是？
   A. 30×30　B. 32×32　C. 34×34　D. 16×16

9. 最大池化（2×2，stride=2）作用在 32×32 特征图上，输出是？
   A. 32×32　B. 16×16　C. 8×8　D. 30×30

10. `BatchNorm` 在推理（eval）阶段使用？
    A. 当前 batch 的均值方差　B. 训练时累积的滑动平均统计量
    C. 固定为 0 和 1　D. 随机统计量

11. `Dropout` 在推理阶段应？
    A. 保持开启　B. 关闭　C. 概率加倍　D. 只对第一层开启

12. 调用 `model.eval()` 会影响？
    A. 只影响 Dropout　B. 只影响 BatchNorm
    C. Dropout 和 BatchNorm 等模块的训练/推理行为　D. 没有任何影响

13. 把模型和张量放到 GPU 上，正确做法是？
    A. `model.gpu()`　B. `model.to(device)` 和 `tensor.to(device)`
    C. 自动发生　D. 只能重新定义

14. 保存模型时更推荐保存？
    A. 整个模型对象　B. `state_dict()`　C. 训练日志　D. 优化器对象

15. `with torch.no_grad():` 的作用是？
    A. 关闭梯度计算，节省显存/加速推理
    B. 清空梯度
    C. 冻结模型参数
    D. 切换到 CPU

## 二、填空题（10 题，每题 2 分，共 20 分）

16. `torch.zeros(2, 3).shape` 的结果是 `________`。

17. 卷积输出尺寸公式是 `________`（输入 W、核 F、padding P、stride S）。

18. 32×32 经过 2×2、stride=2 的最大池化后尺寸是 `________`。

19. `nn.CrossEntropyLoss` 内部等价于 `________` + `________`。

20. 一次参数更新的正确顺序是：前向 → `loss.backward()` → `________` → `________`。

21. `model.parameters()` 返回的是 `________`。

22. `torch.no_grad()` 的主要用途是 `________`。

23. 一个 epoch 表示 `________`；一个 iteration 表示 `________`。

24. BatchNorm 在训练阶段更新 `________`，推理阶段使用它们。

25. 学习率调度器（scheduler）的作用是 `________`。

## 三、判断题（5 题，每题 2 分，共 10 分）

26. 如果忘记调用 `optimizer.zero_grad()`，梯度会在不同 batch 之间累加。（　）

27. `model.eval()` 会自动关闭 Dropout 并让 BatchNorm 使用滑动统计量。（　）

28. 新建的 PyTorch 张量默认位于 GPU 上。（　）

29. `CrossEntropyLoss` 要求标签是 one-hot 编码。（　）

30. 保存 `state_dict()` 比保存整个模型对象更推荐。（　）

## 四、代码与简答题（4 题，每题 10 分，共 40 分）

31. 写出一个完整的 PyTorch 训练循环（伪代码或可运行代码），包含：取 batch、前向、算损失、反向、更新、清梯度。

32. 一个 CNN 结构：输入 1×28×28 → Conv(1→8, 3×3, padding=1) → ReLU → MaxPool(2×2) → Conv(8→16, 3×3, padding=1) → ReLU → MaxPool(2×2) → Flatten → Linear(?, 10)。
    求：两次卷积后的特征图尺寸、Flatten 后的维度、Linear 的输入维度，以及卷积层总参数量（含偏置）。

33. 解释 `model.train()` 与 `model.eval()` 的区别。如果训练时忘记切换回 `eval()` 做评估，指标会怎样？为什么？

34. 训练集 loss 持续下降、验证集 loss 先降后升，说明什么？给出至少 3 种缓解方法。

---

## 评分说明

- 代码题按关键步骤给分，顺序错误（如先 step 再 backward）扣 4 分。
- 计算题按公式、代入、结果分配分数。
- **低于 80 分：重做 W9-W10 的训练脚本，一周后补考。**
