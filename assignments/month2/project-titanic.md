# 第 2 月大作业 · 项目：泰坦尼克端到端 ML Pipeline

> 对应：W5-W6（机器学习核心 + 经典模型）
> 类型：个人项目｜建议用时：8-10 小时
> 提交：`work/month2-titanic/`，包含代码、notebook、测试、报告、模型文件

## 1. 项目目标

不是“跑一个 Kaggle 提交”，而是证明你掌握了**工程化的机器学习流程**：

- 数据划分正确，**没有任何泄漏**
- 预处理用 `Pipeline` 封装，训练/推理行为一致
- 至少 3 个模型做交叉验证对比
- 有可复现的指标、混淆矩阵和错误分析
- 模型能保存、加载、对新样本预测

## 2. 数据

- 训练集：Kaggle Titanic `train.csv`（891 行）
- 本地验证：从 train 中分层切出 20% 作为 holdout，**只在最终评估用一次**
- 测试集：`test.csv` 可用于生成提交文件（可选）

字段：`PassengerId, Survived, Pclass, Name, Sex, Age, SibSp, Parch, Ticket, Fare, Cabin, Embarked`。

## 3. 功能需求

### 3.1 数据探索（notebook）

- 缺失值统计表（数量 + 比例）
- 目标分布（生存率）
- 至少 5 张图：生存率 vs 性别/舱位/年龄分布/票价分布/家庭规模
- 3 条以上从图中得到的结论

### 3.2 特征工程（至少 4 个）

建议（不限于）：

- `Title`：从 `Name` 提取称谓（Mr/Miss/Mrs/Master/Rare）
- `FamilySize = SibSp + Parch + 1`
- `IsAlone = FamilySize == 1`
- `FarePerPerson = Fare / FamilySize`
- `Age` 缺失按 `Pclass + Sex` 分组中位数填充
- `Cabin` 缺失填 `"Unknown"`，取首字母作为 `Deck`
- `Embarked` 缺失填众数

### 3.3 建模

- 预处理：数值列（标准化/中位数填充）+ 类别列（众数填充 + OneHot）
- 用 `ColumnTransformer` + `Pipeline`，**只能在训练集上 fit**
- 至少 3 个模型：
  1. LogisticRegression
  2. RandomForestClassifier
  3. GradientBoostingClassifier 或 HistGradientBoosting
- 5 折分层交叉验证，输出 mean ± std
- 选 CV 最好的模型，在 holdout 上评估一次

### 3.4 评估

输出并写入 `report.md`：

- Accuracy、Precision、Recall、F1、ROC-AUC
- 混淆矩阵
- 特征重要性（树模型）或系数（逻辑回归）
- 错误分析：至少看 10 个错分样本，总结 3 类错误原因

### 3.5 工程化

- `python -m titanic train --data data/train.csv --model-out models/model.joblib`
- `python -m titanic predict --model models/model.joblib --input data/sample.csv --output preds.csv`
- 训练脚本固定随机种子（`random_state=42`）
- 保存模型时同时保存特征列顺序和类别编码器（可用 `joblib` 保存整个 Pipeline）
- 推理时对缺失列/多余列给出明确报错

## 4. 验收标准（100 分）

| 编号 | 验收项 | 通过条件 | 分值 |
|:--|:--|:--|:--:|
| A1 | EDA | 缺失值表 + 5 张图 + 3 条结论 | 10 |
| A2 | 特征工程 | ≥4 个特征，逻辑写清楚，无目标泄漏 | 12 |
| A3 | Pipeline | 预处理全部封装，训练集 fit、验证集 transform | 12 |
| A4 | 模型对比 | ≥3 个模型，5 折 CV，mean±std 表格 | 12 |
| A5 | 指标 | holdout Accuracy ≥0.78，ROC-AUC ≥0.82 | 12 |
| A6 | 评估报告 | 混淆矩阵 + 分类报告 + 错误分析 | 10 |
| A7 | 可复现 | 固定种子，重跑指标波动 ≤0.005 | 8 |
| A8 | 推理 CLI | 保存/加载后预测一致；异常输入有提示 | 10 |
| A9 | 测试 | pytest ≥10 个用例全部通过 | 10 |
| A10 | README/报告 | 一键复现步骤、结论清晰 | 4 |

**通过线：80 分。A2（泄漏）、A3（Pipeline）、A9（测试）任一为 0 则整体不通过。**

## 5. 测试用例表

| ID | 类型 | 前置 | 操作 | 预期 |
|:--|:--|:--|:--|:--|
| T01 | 数据 | train.csv | 加载 | 891 行，12 列 |
| T02 | 数据 | — | 检查缺失 | Age/Cabin/Embarked 缺失数正确 |
| T03 | 划分 | — | `train_test_split(stratify=y)` | 训练/验证生存率差 <0.02 |
| T04 | 泄漏 | — | 检查 pipeline | 只在训练折 fit，验证折只 transform |
| T05 | 特征 | Name="Braund, Mr. Owen" | 提取 Title | 得到 "Mr" |
| T06 | 特征 | SibSp=1, Parch=0 | FamilySize | 2 |
| T07 | 特征 | 缺失 Age | 填充 | 填充值来自训练集分组中位数，不是全量 |
| T08 | 特征 | Cabin 缺失 | 处理 | Deck = "Unknown" |
| T09 | 模型 | — | 训练 3 个模型 | 全部能 fit，无异常 |
| T10 | CV | — | 5 折 CV | 输出 5 个分数，mean/std 合理 |
| T11 | 指标 | holdout | 评估 | Accuracy ≥0.78，AUC ≥0.82 |
| T12 | 复现 | 种子 42 | 连跑两次 | 指标完全一致（或差 <1e-9） |
| T13 | 保存 | — | joblib dump/load | 加载后同一输入预测一致 |
| T14 | 推理 | 单行 DataFrame | predict | 输出 0/1 或概率，形状正确 |
| T15 | 推理 | 缺列 | predict | 抛出清晰错误（缺哪些列） |
| T16 | 推理 | 多余列 | predict | 忽略或明确提示，不崩溃 |
| T17 | 推理 | 未知类别（如 Deck="Z"） | predict | OneHot 的 `handle_unknown` 不报错 |
| T18 | 边界 | 空 DataFrame | predict | 返回空结果或明确错误 |
| T19 | 边界 | Age 为负数/999 | 训练 | 有异常值处理或说明 |
| T20 | 泄漏 | 目标编码 | 检查 | 不允许用全体数据的目标均值编码 |
| T21 | 报告 | — | 打开 report.md | 含指标表/混淆矩阵/错误分析 |
| T22 | CLI | — | `train --help` | 参数说明完整 |
| T23 | 测试 | — | `pytest -q` | 全部通过 |

## 6. 提交物

```
work/month2-titanic/
├── titanic/
│   ├── __init__.py
│   ├── __main__.py
│   ├── data.py          # 加载/划分
│   ├── features.py      # 特征工程 + ColumnTransformer
│   ├── train.py         # 训练/CV/保存
│   └── predict.py
├── notebooks/01_eda.ipynb
├── tests/test_features.py
├── tests/test_pipeline.py
├── data/train.csv
├── models/model.joblib
├── report.md
└── README.md
```

## 7. 评分细则

- **正确性 40 分**：无泄漏、Pipeline、指标达标。
- **工程 30 分**：CLI、保存加载、异常处理、测试。
- **分析 20 分**：EDA 结论、错误分析是否有洞察。
- **文档 10 分**：陌生人能按 README 复现。

## 8. 自测命令

```bash
python -m titanic train --data data/train.csv --model-out models/model.joblib
python -m titanic predict --model models/model.joblib --input data/sample.csv --output preds.csv
pytest -q
```
