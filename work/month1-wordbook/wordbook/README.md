# wordbook · 命令行单词本

一个离线可用的命令行单词本，使用 `dataclasses-json` 序列化，其余使用 Python 标准库。

## 运行方式

要求 Python 3.10+，依赖 `dataclasses-json`。在 `month1-wordbook` 目录下执行：

```bash
python -m pip install -e .
python -m wordbook --help
python -m wordbook add apple --meaning "苹果"
python -m wordbook add banana --meaning "香蕉"
python -m wordbook list
python -m wordbook list --limit 10
python -m wordbook search app
python -m wordbook review --count 5
python -m wordbook delete apple
python -m wordbook stats
python -m wordbook export --format csv --out words.csv
python -m wordbook export --format json --out words.json
```

`--data` 用来指定其他数据文件，写在子命令前后都可以：

```bash
python -m wordbook --data /tmp/words.json list
python -m wordbook list --data /tmp/words.json
```

默认数据文件是当前目录下的 `data/words.json`。文件不存在时会自动创建。

## 数据格式

```json
{
  "version": 1,
  "words": [
    {"word": "apple", "meaning": "苹果", "created_at": "2026-12-20T10:00:00"}
  ]
}
```

- 单词统一转成小写保存；搜索不区分大小写，且同时匹配单词和释义。
- 文件损坏或结构不合法时，会打印错误并以退出码 2 结束，不会覆盖原文件。
- 写入走「同目录临时文件 → fsync → os.replace」，避免崩溃时留下半截 JSON。
- 修改类命令（add/delete）使用文件锁，避免两个进程同时读改写时互相覆盖。

## 退出码

| 退出码 | 含义 |
| --- | --- |
| 0 | 成功 |
| 1 | 业务失败：单词已存在、单词不存在、搜索无结果、词库为空等 |
| 2 | 输入不合法、JSON 损坏、无权限或其他读写失败 |

## 设计说明

- `wordbook/models.py`：`Word`、`WordBook`、`WordBookStats`，不直接碰文件。`Word` 用 `DataClassJsonMixin` 加 `config(encoder=datetime.isoformat, decoder=datetime.fromisoformat)` 序列化 `created_at`。
- `wordbook/storage.py`：读取、原子写入、文件锁、CSV/JSON 导出。
- `wordbook/argparser.py`：argparse 子命令定义与参数校验。
- `wordbook/__main__.py`：`main(argv)` 命令分发和统一错误处理。

## 测试

```bash
python -m unittest discover -s tests -v
# 安装 pytest 后也可以：
python -m pytest -q
```

## 已知限制

- 尚未支持从 CSV 导入。
- review 的错题只在本次输出里汇总，不持久化记录。
- created_at 使用本机时间，不带时区信息。
- 文件锁依赖 POSIX `fcntl`；Windows 上会退化为不加锁。
- 不兼容旧的 `dataDir` + `words` 对象格式的数据文件。
- 单词和释义没有额外的长度上限（例如 200 字符的单词会原样保存）。
