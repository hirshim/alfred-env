#!/usr/bin/env python3
"""Alfred workflow: 環境変数の一覧表示・検索"""

import json
import os
import sys


def get_env_items(query: str = "") -> list:
    """環境変数を取得してAlfred形式のアイテムリストを返す"""
    items = []
    query_upper = query.upper()

    for name, value in sorted(os.environ.items()):
        # クエリがある場合はフィルタリング
        if query and query_upper not in name.upper():
            continue

        # 長い値は省略して表示
        display_value = value if len(value) <= 80 else value[:77] + "..."

        items.append({
            "title": name,
            "subtitle": display_value,
            "arg": value,
            "text": {
                "copy": value,
                "largetype": f"{name}={value}"
            },
            "mods": {
                "cmd": {
                    "subtitle": f"Copy: {name}",
                    "arg": name
                }
            }
        })

    if not items:
        items.append({
            "title": "環境変数が見つかりません",
            "subtitle": f"検索: {query}",
            "valid": False
        })

    return items


def main():
    query = sys.argv[1] if len(sys.argv) > 1 else ""
    items = get_env_items(query.strip())
    output = {"items": items}
    print(json.dumps(output, ensure_ascii=False))


if __name__ == "__main__":
    main()
