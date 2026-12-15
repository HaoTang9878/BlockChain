# Naivecoin：TypeScript 主线

本目录从第 5 周开始使用。现在故意不生成 TypeScript 代码，避免一开始就陷入旧依赖和工具链配置。

## 目标

按章节重写一个教学用加密货币，覆盖：

- 区块和链
- HTTP 与 WebSocket 节点通信
- PoW 和难度
- UTXO 与交易池
- ECDSA 钱包和签名
- 交易转发
- 区块浏览器

## 开始前准备

- 完成 Python 主线的第 1–4 周。
- 掌握 TypeScript 的接口、类型别名、泛型和异步函数。
- 使用当前 Node LTS，不使用仓库里 2017 年的旧依赖版本。
- 新建现代化项目，只参考原教程的章节和算法，不直接复制旧 `package.json`。

建议栈：

- Node.js LTS
- TypeScript
- Express
- `ws`
- Vitest

## 章节安排

| 周次 | 章节 | 验收 |
|---|---|---|
| 5 | 区块、链、HTTP 接口 | 两个节点可以同步区块 |
| 6 | UTXO、钱包、mempool、coinbase | 可查询余额、签名并发送交易 |
| 7 | 交易转发、钱包 UI、区块浏览器 | 两个节点完整演示 |
| 8 | 安全测试、README、架构图 | 可展示的玩具加密货币 |

## 参考资源

- [Naivecoin 教程](https://lhartikk.github.io/)
- [lhartikk/naivecoin](https://github.com/lhartikk/naivecoin)
- [NaivecoinStake](https://naivecoinstake.learn.uno/)

## 开始第 5 周时再做的事

```bash
nvm install --lts
nvm use --lts
node --version
npm --version
```

然后在本目录初始化一个新的 TypeScript 项目，而不是直接运行参考仓库。
