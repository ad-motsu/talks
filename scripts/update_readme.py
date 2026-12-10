#!/usr/bin/env python3
"""_data/talks.yml から README.md の資料一覧表を作り直す。

使い方: python3 scripts/update_readme.py
README.md の <!-- TALKS:START --> と <!-- TALKS:END --> の間を置き換えます。
"""
from pathlib import Path
import datetime
import re
import sys

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_data" / "talks.yml"
README = ROOT / "README.md"
START, END = "<!-- TALKS:START -->", "<!-- TALKS:END -->"


def cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def link(label: str, url: str | None) -> str:
    return f"[{cell(label)}]({url})" if url else cell(label)


def build_table(talks: list[dict]) -> str:
    if not talks:
        return "_まだ資料はありません。_"
    talks = sorted(talks, key=lambda t: str(t["date"]), reverse=True)
    rows = ["| 日付 | イベント | タイトル | 形式 | 資料 |", "| --- | --- | --- | --- | --- |"]
    for t in talks:
        date = t["date"]
        if isinstance(date, (datetime.date, datetime.datetime)):
            date = date.strftime("%Y-%m-%d")
        title_url = f"./{t['path']}/" if t.get("path") else t.get("slides")
        materials = []
        if t.get("slides"):
            materials.append(f"[スライド]({t['slides']})")
        if t.get("video"):
            materials.append(f"[動画]({t['video']})")
        if t.get("path"):
            materials.append(f"[フォルダ](./{t['path']}/)")
        rows.append(
            "| {} | {} | {} | {} | {} |".format(
                date,
                link(t["event"], t.get("event_url")),
                link(t["title"], title_url),
                cell(t.get("type", "")),
                " / ".join(materials),
            )
        )
    return "\n".join(rows)


def main() -> int:
    talks = yaml.safe_load(DATA.read_text(encoding="utf-8")) or []
    for i, t in enumerate(talks):
        missing = [k for k in ("date", "event", "title") if not t.get(k)]
        if missing:
            print(f"talks.yml の {i + 1} 件目に必須項目がありません: {', '.join(missing)}", file=sys.stderr)
            return 1

    readme = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(readme):
        print("README.md にマーカーが見つかりません", file=sys.stderr)
        return 1
    new = pattern.sub(lambda _: f"{START}\n{build_table(talks)}\n{END}", readme)
    if new != readme:
        README.write_text(new, encoding="utf-8")
        print("README.md を更新しました")
    else:
        print("README.md は最新です")
    return 0


if __name__ == "__main__":
    sys.exit(main())
