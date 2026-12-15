# 第 1 周：哈希链与防篡改

## 本周目标

完成一条只存在于内存中的最小哈希链，并做到：

- 每个区块都能计算稳定、唯一的 SHA-256 哈希。
- 每个新区块保存前一个区块的哈希。
- 修改任意历史字段后，链校验失败。

本周不写 Flask，也不做挖矿和交易签名。

## 时间预算：10 小时

| 时间 | 任务 | 产出 |
|---|---|---|
| Day 1（2h） | 环境检查、运行骨架、阅读代码、补 5 个术语 | 环境可用，术语表开始填写 |
| Day 2（2h） | 实现 `Block.compute_hash()` 和 `Block.to_dict()` | 哈希稳定且可序列化 |
| Day 3（2h） | 实现 genesis、`latest_block()`、`add_block()` | 能创建并连接区块 |
| Day 4（2h） | 实现 `is_valid()` | 能识别被篡改的链 |
| Day 5（1h） | 给 `main.py` 加简单命令行输出 | 可打印链状态 |
| 周末（1h） | 补测试、README、术语表和周记 | 本周可验收 |

## Day 1：先让环境跑起来

```bash
cd phase1-python
source .venv/bin/activate
python main.py
pytest -q
```

阅读：

- `phase1-python/minichain/block.py`
- `phase1-python/minichain/chain.py`
- `notes/glossary.md` 的前 9 个术语

今天只要求跑通，不要求实现区块链。

## Day 2：实现区块哈希

完成 `Block.compute_hash()`：

- 把 `index`、`timestamp`、`transactions`、`previous_hash`、`nonce` 都纳入哈希。
- 使用 `hashlib.sha256`。
- 返回 64 位十六进制字符串。
- 确保同样内容得到同样结果，字段变化后哈希必须变化。

完成 `Block.to_dict()`，让区块可以转换为 JSON 可序列化的字典。

建议至少写 3 个测试：

1. 同一个区块重复计算得到同一个哈希。
2. 修改任意一个字段，哈希改变。
3. 哈希长度是 64。

## Day 3：创建 Genesis 并连接区块

完成：

- `Blockchain.create_genesis_block()`：索引为 0，`previous_hash` 使用字符串 `"0"`。
- `Blockchain.latest_block()`：返回当前最后一个区块。
- `Blockchain.add_block()`：把新区块的 `previous_hash` 指向当前最后一个区块。

检查：

- 第一个区块是 genesis。
- 第二个区块的 `previous_hash` 等于 genesis 的哈希。
- 区块索引连续递增。
- `timestamp`、`nonce` 等字段没有被意外共享。

## Day 4：实现链校验

完成 `Blockchain.is_valid()`：

- 重新计算每个区块的哈希。
- 检查当前区块的 `previous_hash` 是否等于前一个区块的哈希。
- 检查索引是否连续。
- 检查 genesis 的 `previous_hash` 是否为 `"0"`。

写一个篡改测试：

1. 创建至少 3 个区块。
2. 修改中间区块的一笔交易金额。
3. 确认 `is_valid()` 返回 `False`。

## Day 5：做一个最小 CLI

修改 `phase1-python/main.py`，让它至少能：

- 创建一个链。
- 添加 2–3 个区块。
- 打印索引、哈希和前驱哈希。
- 打印链是否有效。

不要求界面漂亮，能看懂即可。

## 本周验收

- [ ] `pytest -q` 全部通过。
- [ ] `python main.py` 可以运行。
- [ ] 区块哈希为 64 位十六进制字符串。
- [ ] 任意字段变化会导致哈希变化。
- [ ] 新区块正确指向 `previous_hash`。
- [ ] 修改历史交易后，`is_valid()` 返回 `False`。
- [ ] 至少写了 5 个测试。
- [ ] 术语表前 9 个术语用自己的话填写。
- [ ] 更新 `notes/weekly-log.md`。
- [ ] 完成一次 Git 提交。

## 卡住时怎么办

1. 先写一个最小复现脚本。
2. 打印中间值：区块字典、哈希输入字符串、计算出的哈希。
3. 查看 Python 异常栈的最后一行。
4. 超过 30 分钟再打开参考仓库，只看对应函数。
5. 看懂后关闭参考代码，自己重新写一遍。

## 第 1 周不要做的事

- 不要引入数据库。
- 不要写 Flask API。
- 不要实现挖矿。
- 不要做钱包和签名。
- 不要同时开始 TypeScript。
