# pairwise-recording-chunk-merge

## 领域

应用开发

## 主题

会议录制分段续录与合并

## 说明

写入按续录、合并按序拼、导出按转码。

## 目录

- `web/__init__.py`
- `web/recmerge.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_recmerge.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
