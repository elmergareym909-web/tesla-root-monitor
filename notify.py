#!/usr/bin/env python3
"""增量事件推送：SMTP 邮件 / Telegram Bot。未配置时静默跳过。"""
from __future__ import annotations

import json
import os
import smtplib
import urllib.parse
import urllib.request
from email.message import EmailMessage

PRIO = {"P0": 0, "P1": 1, "P2": 2}


def dispatch(payload: dict, cfg: dict) -> None:
    nc = cfg.get("notification", {})
    min_prio = cfg.get("thresholds", {}).get("min_notify_priority", "P1")
    events = [e for e in payload.get("events", []) if PRIO.get(e["priority"], 9) <= PRIO.get(min_prio, 1)]
    if not events:
        return
    subject = f"[TeslaRootMonitor] {len(events)} 条新事件 · {payload.get('generated_at', '')[:16]}"
    body = "\n".join(
        f"{e['priority']} [{e['type']}] {e['title']}\n    {e['detail']}\n    {e.get('url', '')}"
        for e in events[:40]
    )

    mail = nc.get("email", {})
    if mail.get("enabled") and mail.get("to"):
        password = os.environ.get(mail.get("password_env", ""), "")
        if password:
            msg = EmailMessage()
            msg["Subject"] = subject
            msg["From"] = mail["from"]
            msg["To"] = ", ".join(mail["to"])
            msg.set_content(body)
            try:
                if mail.get("use_ssl", True):
                    with smtplib.SMTP_SSL(mail["smtp_host"], int(mail["smtp_port"]), timeout=15) as s:
                        s.login(mail["username"], password)
                        s.send_message(msg)
                else:
                    with smtplib.SMTP(mail["smtp_host"], int(mail["smtp_port"]), timeout=15) as s:
                        s.starttls()
                        s.login(mail["username"], password)
                        s.send_message(msg)
                print("已发送邮件通知")
            except Exception as e:
                print("邮件通知失败:", type(e).__name__, e)
        else:
            print("邮件通知已启用但未设置环境变量", mail.get("password_env"))

    tg = nc.get("telegram", {})
    token = os.environ.get(tg.get("bot_token_env", ""), "")
    if tg.get("enabled") and token and tg.get("chat_id"):
        text = (subject + "\n\n" + body)[:4000]
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        data = urllib.parse.urlencode({"chat_id": tg["chat_id"], "text": text}).encode("utf-8")
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "tesla-root-monitor/1.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                json.loads(r.read().decode("utf-8"))
            print("已发送 Telegram 通知")
        except Exception as e:
            print("Telegram 通知失败:", type(e).__name__, e)
