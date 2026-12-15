# MiniChain：Python 主线

用 4 周实现一个教学用迷你区块链。目标不是“发币”，而是搞清楚区块、哈希、共识、交易和节点如何组合起来。

## 快速开始

```bash
cd phase1-python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -r requirements.txt
python main.py
pytest -q
```

## 项目结构

```text
phase1-python/
├── main.py
├── minichain/
│   ├── __init__.py
│   ├── block.py
│   └── chain.py
├── pytest.ini
├── requirements.txt
└── tests/
    └── test_scaffold.py
```

- `block.py`：区块数据结构和哈希接口。
- `chain.py`：链、创世区块、添加区块和校验。
- `main.py`：当前是最小可运行入口，第 1 周会扩展成 CLI。
- `tests/`：所有测试都必须能通过 `pytest -q` 运行。

## 4 周里程碑

### 第 1 周：哈希链

- 实现 `Block.compute_hash()`。
- 实现 `Block.to_dict()`。
- 创建 genesis block。
- 实现 `add_block()` 和 `is_valid()`。
- 检测历史数据篡改。

详细任务见 [../notes/week-01.md](../notes/week-01.md)。

### 第 2 周：交易与 HTTP API

- 设计交易数据结构。
- 用 Flask 提供 `/chain`、`/transactions/new`、`/mine`。
- 实现余额检查和简单双花检查。
- 支持注册其他节点。

### 第 3 周：PoW 与共识

- 实现 nonce 搜索和难度目标。
- 把交易池打包进区块。
- 实现最长链共识。
- 启动 5000、5001、5002 三个节点做同步实验。

### 第 4 周：签名、持久化与测试

- 用 ECDSA 对交易签名和验签。
- 加入地址、nonce 和重放保护。
- 用 JSON 或 SQLite 持久化链。
- 补测试、README、架构图和威胁模型。

## 设计约束

- 每个区块必须包含完整的交易列表。
- 哈希必须覆盖所有关键字段。
- 校验时必须重新计算哈希，不能只相信区块里保存的哈希。
- 不使用可变默认参数共享交易列表。
- 所有与交易金额相关的输入都要做类型和范围检查。

## 完成标准

- 能在无数据库的情况下创建和校验链。
- 修改任意历史交易后，链校验失败。
- 至少 10 个有意义的测试。
- 两个节点可以同步。
- 无效签名、余额不足、重复 nonce 的交易会被拒绝。
- README 能说明教学链与生产链的差距。

## 参考教程

- [Python: Learn Blockchains by Building One](https://hackernoon.com/learn-blockchains-by-building-one-117428612f46)
- [dvf/blockchain](https://github.com/dvf/blockchain)
- [Bitcoin 白皮书](https://bitcoin.org/bitcoin.pdf)
