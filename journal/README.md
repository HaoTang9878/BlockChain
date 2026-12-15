# 每日学习轨迹

这个目录记录“每天实际发生了什么”，与周计划互补：

- [notes/week-01.md](../notes/week-01.md)：本周要做什么。
- `journal/YYYY/YYYY-MM-DD.md`：当天实际做了什么、怎么想的、卡在哪里。
- [notes/weekly-log.md](../notes/weekly-log.md)：周末汇总。

## 生成当天记录

在仓库根目录执行：

```bash
python3 scripts/new_study_log.py
```

指定日期、阶段和计划时长：

```bash
python3 scripts/new_study_log.py \
  --date 2026-12-15 \
  --phase phase1-python \
  --hours 1.5
```

脚本只会创建新文件，不会覆盖已有记录；`INDEX.md` 会根据现有日志自动重建，并按日期倒序排列。

## 每天怎么记

不要写“今天看了区块链教程”这种流水账。至少回答：

1. 今天的目标是什么？
2. 实际写了哪些代码，运行结果是什么？
3. 哪个概念以前模糊，现在能用自己的话解释？
4. 最花时间的 bug 是什么，根因是什么？
5. 明天第一步做什么？

有报错时，贴最小错误信息或关键栈，不要贴整个终端历史。

## 每天怎么提交

```bash
git add journal
git commit -m "study: 2026-12-15 hash chain"
git push
```

以后可以直接看学习轨迹：

```bash
git log --oneline -- journal/
```

## 注意

- 不记录 API key、私钥、种子短语、密码或任何真实资产信息。
- 参考代码和生成物不要放进 `journal/`。
- 周计划可以调整，但每日记录要写真实结果，不要为了“好看”补写。
