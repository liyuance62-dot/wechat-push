"""Send the daily WeChat message through Server酱."""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "config.json"
BEIJING = timezone(timedelta(hours=8))


def load_config() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def build_message(config: dict) -> tuple[str, str]:
    now = datetime.now(BEIJING)
    weekdays = ["一", "二", "三", "四", "五", "六", "日"]
    date_text = f"{now:%Y年%m月%d日} 星期{weekdays[now.weekday()]}"
    title = config.get("title", "每日提醒")
    body = config.get("body", "早上好，别忘了完成今天的计划。")
    content = f"## {date_text}\n\n{body}"
    return title, content


def send(send_key: str, title: str, content: str) -> None:
    endpoint = f"https://sctapi.ftqq.com/{urllib.parse.quote(send_key, safe='')}.send"
    payload = urllib.parse.urlencode({"title": title, "desp": content}).encode()
    request = urllib.request.Request(endpoint, data=payload, method="POST")
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))
    if result.get("code") != 0:
        raise RuntimeError(f"Server酱返回失败：{result}")


def main() -> None:
    send_key = os.environ.get("SERVERCHAN_SENDKEY", "").strip()
    if not send_key:
        raise RuntimeError("未设置 SERVERCHAN_SENDKEY")
    title, content = build_message(load_config())
    send(send_key, title, content)
    print(f"推送成功：{title}")


if __name__ == "__main__":
    main()
