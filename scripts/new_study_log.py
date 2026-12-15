#!/usr/bin/env python3
"""Create a daily learning journal entry and rebuild its index."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOURNAL_DIR = ROOT / "journal"
TEMPLATE_PATH = JOURNAL_DIR / "TEMPLATE.md"
INDEX_PATH = JOURNAL_DIR / "INDEX.md"

INDEX_HEADER = """# 每日学习轨迹索引

> 此文件由 `scripts/new_study_log.py` 自动生成，请勿手工编辑。

| 日期 | 阶段 | 记录 |
|---|---|---|
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a daily learning journal entry."
    )
    parser.add_argument(
        "--date",
        dest="day",
        type=date.fromisoformat,
        default=date.today(),
        help="Entry date in YYYY-MM-DD format. Defaults to today.",
    )
    parser.add_argument(
        "--phase",
        default="phase1-python",
        help="Current learning phase. Defaults to phase1-python.",
    )
    parser.add_argument(
        "--hours",
        type=float,
        default=1.0,
        help="Planned study hours for the day. Defaults to 1.0.",
    )
    args = parser.parse_args()

    if args.hours <= 0:
        parser.error("--hours must be greater than 0")

    return args


def rebuild_index() -> None:
    rows: list[str] = []
    entries = sorted(JOURNAL_DIR.glob("[0-9][0-9][0-9][0-9]/*.md"), reverse=True)

    for entry in entries:
        phase = "未填写"
        for line in entry.read_text(encoding="utf-8").splitlines():
            if line.startswith("phase:"):
                phase = line.partition(":")[2].strip() or "未填写"
                break

        safe_phase = phase.replace("|", "\\|")
        relative_path = entry.relative_to(JOURNAL_DIR).as_posix()
        rows.append(f"| {entry.stem} | {safe_phase} | [{entry.stem}]({relative_path}) |")

    content = INDEX_HEADER
    if rows:
        content += "\n".join(rows) + "\n"

    INDEX_PATH.write_text(content, encoding="utf-8")


def main() -> None:
    args = parse_args()
    day = args.day
    entry_dir = JOURNAL_DIR / f"{day.year:04d}"
    entry_path = entry_dir / f"{day.isoformat()}.md"

    entry_dir.mkdir(parents=True, exist_ok=True)

    if entry_path.exists():
        print(f"exists: {entry_path.relative_to(ROOT)} (left unchanged)")
    else:
        content = TEMPLATE_PATH.read_text(encoding="utf-8")
        content = (
            content.replace("__DATE__", day.isoformat())
            .replace("__PHASE__", args.phase)
            .replace("__PLANNED_HOURS__", f"{args.hours:g}")
        )
        entry_path.write_text(content, encoding="utf-8")
        print(f"created: {entry_path.relative_to(ROOT)}")

    rebuild_index()
    print(f"index:   {INDEX_PATH.relative_to(ROOT)}")
    print("\nNext:")
    print(f"  1. Fill in {entry_path.relative_to(ROOT)}")
    print(
        f"  2. git add journal && "
        f"git commit -m 'study: {day.isoformat()}'"
    )
    print("  3. git push")


if __name__ == "__main__":
    main()
