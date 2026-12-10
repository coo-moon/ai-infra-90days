# 第 1 月大作业 · 项目：命令行单词本 v2

> 对应：W1-W2（Python 基础 + 进阶）
> 类型：个人项目｜建议用时：6-8 小时（可拆到两个周末）
> 提交：`work/month1-wordbook/`，包含源码、测试、README、`data/words.json` 示例

## 1. 项目目标

做一个**离线可用、数据不丢、可测试**的命令行单词本。重点不是功能多，而是：

- 结构清晰（函数/类拆分合理）
- 文件读写安全（异常、原子写入）
- 有单元测试（pytest）
- 有 README（别人能照着跑起来）

## 2. 功能需求

### 2.1 命令

| 命令 | 说明 | 示例 |
|:--|:--|:--|
| `add` | 添加单词和释义；重复单词不覆盖，提示已存在 | `python -m wordbook add apple --meaning "苹果"` |
| `list` | 按字母序列出，可限制数量 | `python -m wordbook list --limit 10` |
| `search` | 按单词或释义模糊搜索 | `python -m wordbook search app` |
| `review` | 随机抽 N 个单词，进入自测模式 | `python -m wordbook review --count 5` |
| `delete` | 删除单词；不存在时给出提示 | `python -m wordbook delete apple` |
| `stats` | 显示总数、首字母分布、最近添加的 5 个 | `python -m wordbook stats` |
| `export` | 导出为 CSV 或 JSON | `python -m wordbook export --format csv --out words.csv` |

### 2.2 数据与健壮性

- 数据文件默认 `data/words.json`，可用 `--data` 指定其他路径。
- JSON 结构建议：
  ```json
  {
    "version": 1,
    "words": [
      {"word": "apple", "meaning": "苹果", "created_at": "2026-12-20T10:00:00"}
    ]
  }
  ```
- 写入必须**原子**：先写临时文件，再 `os.replace`，避免中途崩溃损坏数据。
- 读取时若文件不存在，自动创建空结构；若 JSON 损坏，给出明确错误并退出码 2，不能静默覆盖。
- 所有命令失败时退出码非 0，成功为 0。
- 单词统一转小写存储；搜索不区分大小写。

### 2.3 代码要求

- 至少一个 `dataclass`（如 `Word`）和一个类（如 `WordBook`）。
- 使用 `argparse` 做子命令。
- 类型注解覆盖公开函数。
- 不允许用全局可变状态。
- 只用标准库。

## 3. 验收标准（100 分）

| 编号 | 验收项 | 通过条件 | 分值 |
|:--|:--|:--|:--:|
| A1 | 添加 | 新词写入并持久化；重复词不覆盖且提示 | 8 |
| A2 | 列表 | 按字母序输出；`--limit` 生效 | 6 |
| A3 | 搜索 | 单词/释义均可命中；大小写不敏感 | 8 |
| A4 | 删除 | 删除后重启不恢复；不存在时提示 | 6 |
| A5 | 统计 | 总数、首字母分布、最近 5 条正确 | 8 |
| A6 | 导出 | CSV 有表头；JSON 可被 `json.load` 读回 | 8 |
| A7 | 原子写入 | 模拟写入中断后原文件仍可读 | 10 |
| A8 | 异常处理 | 损坏 JSON / 无权限 / 非法参数均有清晰错误 | 10 |
| A9 | 测试 | `pytest` ≥ 12 个用例，全部通过，覆盖核心路径 | 16 |
| A10 | README | 安装、用法、数据格式、设计说明齐全 | 8 |
| A11 | 代码质量 | 函数拆分合理、命名清晰、无重复代码 | 6 |
| A12 | 加分 | `review` 模式有错题记录；支持导入 CSV | +6 |

**通过线：80 分。A7、A8、A9 任一为 0 分则整体不通过。**

## 4. 测试用例表

| ID | 类型 | 前置条件 | 操作 | 预期结果 |
|:--|:--|:--|:--|:--|
| T01 | 正常 | 空数据文件 | `add apple --meaning 苹果` | 退出码 0；文件中出现 apple |
| T02 | 正常 | 已有 apple | 再次 `add apple --meaning 苹果派` | 退出码 1；提示已存在；释义不变 |
| T03 | 边界 | 空数据文件 | `list` | 输出“暂无单词”，退出码 0 |
| T04 | 正常 | 有 15 个词 | `list --limit 10` | 只输出 10 条，字母序 |
| T05 | 正常 | 有 apple/application | `search app` | 两条都命中 |
| T06 | 边界 | 有 Apple | `search APP` | 能命中（大小写不敏感） |
| T07 | 正常 | 有 apple | `delete apple` | 删除成功；再 `list` 不含 apple |
| T08 | 异常 | 无 banana | `delete banana` | 退出码 1；提示不存在 |
| T09 | 正常 | 有 3 个词 | `stats` | 总数=3；首字母分布正确 |
| T10 | 正常 | 有 3 个词 | `export --format csv --out out.csv` | 文件存在，首行 `word,meaning,created_at` |
| T11 | 正常 | 导出 JSON | 读取导出文件 | `json.load` 成功，条数一致 |
| T12 | 异常 | 数据文件内容为 `{bad` | 任意读命令 | 退出码 2；提示 JSON 解析失败；原文件未被覆盖 |
| T13 | 异常 | 数据目录只读 | `add` | 退出码 2；提示无写权限；不产生半截文件 |
| T14 | 异常 | — | `add`（缺少 word） | argparse 报错，退出码 2 |
| T15 | 异常 | — | `export --format xml` | 退出码 2；提示不支持的格式 |
| T16 | 边界 | 空字符串 | `add "" --meaning x` | 退出码 2；提示单词不能为空 |
| T17 | 边界 | 超长单词（200 字符） | `add` | 允许或明确限制，行为与 README 一致 |
| T18 | 边界 | 中文/emoji 释义 | `add apple --meaning "苹果🍎"` | 保存并从文件读回不乱码 |
| T19 | 并发 | 两个进程同时 add | 同时执行 | 不出现损坏 JSON；至少一个成功 |
| T20 | 持久化 | 添加后退出进程 | 重新启动 `list` | 数据仍在 |
| T21 | 原子性 | 写入时模拟异常（monkeypatch `os.replace`） | `add` | 原文件仍完整可读 |
| T22 | 测试 | — | `pytest -q` | 全部通过，无 warning 失败 |

## 5. 提交物

```
work/month1-wordbook/
├── wordbook/
│   ├── __init__.py
│   ├── __main__.py      # 入口
│   ├── models.py        # Word / WordBook
│   └── storage.py       # 读写与原子替换
├── tests/
│   ├── test_storage.py
│   └── test_cli.py
├── data/words.json      # 示例数据
├── README.md
└── pyproject.toml 或 requirements.txt
```

README 必须包含：一句话简介、安装/运行方式、命令示例、数据格式、已知限制。

## 6. 评分细则

- **功能 50 分**：A1-A6 按用例逐项给分。
- **健壮性 20 分**：A7、A8；原子写入和异常路径必须自己写测试证明。
- **测试 16 分**：用例数量只是门槛，按覆盖的分支给分；没有断言不算。
- **文档 8 分**：README 能让陌生人 5 分钟内跑起来。
- **质量 6 分**：重复代码、超长函数、裸 `except` 都会扣分。

## 7. 自测命令

```bash
python -m wordbook add apple --meaning "苹果"
python -m wordbook add banana --meaning "香蕉"
python -m wordbook list
python -m wordbook search app
python -m wordbook stats
python -m wordbook export --format csv --out /tmp/words.csv
pytest -q
```
