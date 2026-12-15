# Blockchain Learning Lab

一个以“亲手实现”为主的 Blockchain / Cryptocurrency 学习工作区，按每周 10 小时设计。

## 学习路线

1. 第 1–4 周：用 Python 实现一个教学用迷你区块链。
2. 第 5–8 周：用 TypeScript 重做 Naivecoin，补上钱包、签名、UTXO 和交易转发。
3. 第 9–10 周：二选一，继续 Go 深入底层，或转 Solidity/Foundry 做 Web3。

## 当前进度

- [x] 创建工作区骨架
- [x] 搭建 Python 项目骨架
- [x] 建立每日学习轨迹
- [ ] 第 1 周：哈希链与防篡改
- [ ] 第 2 周：交易、Flask API 与多节点同步
- [ ] 第 3 周：PoW、交易池与最长链共识
- [ ] 第 4 周：签名、持久化与测试
- [ ] 第 5–8 周：Naivecoin
- [ ] 第 9–10 周：方向项目

Python 骨架中的 `NotImplementedError` 是故意保留的，需要你在对应周次亲手实现。

## 目录

```text
.
├── README.md
├── notes/
│   ├── glossary.md
│   ├── week-01.md
│   └── weekly-log.md
├── journal/
│   ├── INDEX.md
│   ├── README.md
│   ├── TEMPLATE.md
│   └── 2026/
├── scripts/
│   └── new_study_log.py
├── phase1-python/
│   ├── README.md
│   ├── main.py
│   ├── minichain/
│   ├── pytest.ini
│   ├── requirements.txt
│   └── tests/
├── phase2-naivecoin/
│   └── README.md
└── refs/
    └── README.md
```

## 快速开始

```bash
cd phase1-python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -r requirements.txt
python main.py
pytest -q

# 回到仓库根目录，生成当天的学习记录
cd ..
python3 scripts/new_study_log.py
```

然后从 [notes/week-01.md](notes/week-01.md) 开始。

## 每日记录

每天学习结束前执行：

```bash
python3 scripts/new_study_log.py
```

它会创建 `journal/YYYY/YYYY-MM-DD.md`，并自动重建 `journal/INDEX.md`。已有文件不会被覆盖。

填写时至少写清楚：

- 今天原本要做什么。
- 实际写了哪些代码。
- 哪个概念真正理解了。
- 卡在哪里、根因是什么、怎么解决。
- 明天第一步是什么。

然后提交并推送：

```bash
git add journal
git commit -m "study: YYYY-MM-DD"
git push
```

完整说明见 [journal/README.md](journal/README.md)。每周的详细记录留在 `journal/`，周末只需要把结论汇总到 [notes/weekly-log.md](notes/weekly-log.md)。

## 每周 10 小时

- 3 个工作日：每天 1 小时。
- 周六：4 小时。
- 周日：3 小时。

建议每次学习按“10 分钟复习、45 分钟编码、5 分钟记笔记”进行。周末至少留 1 小时写测试、更新 README 和整理提交。

## 学习规则

- 先自己写，卡住 30 分钟以上再对照参考实现。
- 参考仓库只当“答案册”，不要复制整个项目。
- 每天结束前写当日记录，不要等到周末凭记忆补。
- 每周至少提交一次 Git，提交前更新 [notes/weekly-log.md](notes/weekly-log.md)。
- 每个阶段都要有可运行结果和验收记录。
- 不使用真实私钥、种子短语或主网资产做实验。
- 教学链不是生产系统，不能直接发币或托管真钱。

## 10 周概览

| 周次 | 重点 | 结果 |
|---|---|---|
| 1 | 哈希、Block、Genesis、链校验 | 可检测篡改的哈希链 |
| 2 | 交易、Flask API、节点注册 | 两个节点可以同步 |
| 3 | PoW、交易池、最长链共识 | 三个节点可以收敛到同一条有效链 |
| 4 | ECDSA、签名交易、持久化、pytest | 无效签名被拒绝 |
| 5 | TypeScript 基础、Naivecoin 区块与网络 | 两个节点同步 |
| 6 | UTXO、钱包、mempool、coinbase | 可签名并发送交易 |
| 7 | 交易转发、钱包 UI、区块浏览器 | 完整演示流程 |
| 8 | 安全场景、测试、README、架构图 | 可展示的玩具加密货币 |
| 9–10 | Go 深层实现，或 Solidity/Foundry | 一个方向项目 |
