#!/usr/bin/env python3
"""将 monitor.py 的采集结果渲染为 Markdown 报告。"""
from __future__ import annotations

from datetime import datetime


def _esc(s) -> str:
    return str(s or "").replace("|", "\\|").replace("\n", " ")


def render(payload: dict, cfg: dict) -> str:
    state = payload.get("state", {})
    events = payload.get("events", [])
    repos = state.get("repos", {})
    discovered = state.get("discovered", {})
    fw = state.get("firmware", {})
    known = cfg.get("known_firmware", {})
    lines: list[str] = []

    tag = "基线快照" if payload.get("baseline") else "增量监控报告"
    lines.append(f"# Tesla 车机 Root 开源生态 · {tag}")
    lines.append("")
    lines.append(f"- 生成时间：{payload.get('generated_at')}")
    lines.append(f"- 监控仓库：{payload.get('watched_count')} 个；累计发现：{payload.get('discovered_count')} 个")
    lines.append(f"- GitHub API 请求：{payload.get('api_calls')} 次；"
                 f"GitHub 通道缓存补全：{payload.get('supplement_hits', 0)} 次；"
                 f"剩余配额：{payload.get('rate_limit_remaining')}")
    lines.append(f"- 事件统计：P0 {sum(1 for e in events if e['priority'] == 'P0')} · "
                 f"P1 {sum(1 for e in events if e['priority'] == 'P1')} · "
                 f"P2 {sum(1 for e in events if e['priority'] == 'P2')}")
    lines.append("")

    if payload.get("baseline"):
        lines.append("> 本次为首次基线采集，因此不产生「新增项目 / 新版本」类告警；下一次运行起开始输出增量事件。")
        lines.append("")

    for prio, label in (("P0", "P0 · 高优先级风险"), ("P1", "P1 · 重要变化"), ("P2", "P2 · 常规变化")):
        group = [e for e in events if e["priority"] == prio]
        if not group:
            continue
        lines.append(f"## {label}")
        lines.append("")
        lines.append("| 类型 | 对象 | 标题 | 详情 |")
        lines.append("|---|---|---|---|")
        for e in group:
            title = f"[{_esc(e['title'])}]({e['url']})" if e.get("url") else _esc(e["title"])
            lines.append(f"| {_esc(e['type'])} | {_esc(e['repo'] or '-')} | {title} | {_esc(e['detail'])[:220]} |")
        lines.append("")

    lines.append("## 核心仓库快照")
    lines.append("")
    lines.append("| 仓库 | 路线 | 星标 | 许可 | 最新版本 | 最新提交 | 最近推送 |")
    lines.append("|---|---|---:|---|---|---|---|")
    for name, r in sorted(repos.items(), key=lambda kv: (kv[1].get("tier") != "core", -kv[1].get("stars", 0))):
        url = f"https://github.com/{name}"
        lines.append(f"| [{_esc(name)}]({url}) | {_esc(r.get('route'))} | {r.get('stars', 0)} | "
                     f"{_esc(r.get('license'))} | {_esc(r.get('latest_release') or '-')} | "
                     f"{_esc(r.get('latest_commit') or '-')} | {_esc((r.get('pushed_at') or '')[:10])} |")
    lines.append("")

    top = sorted(discovered.items(), key=lambda kv: -kv[1].get("stars", 0))[:25]
    if top:
        lines.append("## 关键词发现的新项目（按星标 Top 25）")
        lines.append("")
        lines.append("| 仓库 | 路线 | 星标 | 首次发现 | 描述 |")
        lines.append("|---|---|---:|---|---|")
        for name, d in top:
            url = f"https://github.com/{name}"
            lines.append(f"| [{_esc(name)}]({url}) | {_esc(d.get('route'))} | {d.get('stars', 0)} | "
                         f"{_esc((d.get('first_seen') or '')[:10])} | {_esc(d.get('description'))[:120]} |")
        lines.append("")

    lines.append("## 固件版本态势")
    lines.append("")
    lines.append("| 分类 | 版本 |")
    lines.append("|---|---|")
    for label, key in (("已验证存在 udev REMOVE_CMD 路径", "vulnerable_verified"),
                       ("已移除 udev REMOVE_CMD 钩子", "udev_hook_removed"),
                       ("上游确认修复 udev 路径", "udev_patched"),
                       ("LVM PV 路径有实机报告", "lvm_route_reported")):
        vals = known.get(key, [])
        if vals:
            lines.append(f"| {label} | {', '.join(vals)} |")
    seen = fw.get("versions", [])
    if seen:
        lines.append(f"| 固件源最新抓取到的版本（{_esc((fw.get('last_check') or '')[:10])}） | "
                     f"{', '.join(seen[-12:])} |")
    lines.append("")
    lines.append("> 关键点：`2026.38.5.13` 仅修复了 udev `REMOVE_CMD` 路径；"
                 "LVM 恶意 PV 元数据 → LBA0 加载器 → LBA131072 代理是独立技术路线，需分别跟踪。")
    lvm_c = known.get("lvm_route_constraints", {})
    if lvm_c:
        lines.append("")
        lines.append(f"> LVM 路线约束：{lvm_c.get('verified_layout', '')}；"
                     f"证据：{lvm_c.get('evidence', '')}。")
    lines.append("")

    lines.append("## 风险与合规提示")
    lines.append("")
    lines.append("- 仅用于自有或明确授权车辆、驻车环境；Root 可能影响保修与车辆功能。")
    lines.append("- 严格区分「研究监控」与「实机操作」；本报告只采集公开仓库元数据与 README，不执行任何利用代码。")
    lines.append("- 关注两类供应链风险：公开示例 SSH 私钥被复用、以及仓库新增卡密/联网激活或改为非 OSI 许可。")
    lines.append("")

    if payload.get("warnings"):
        lines.append("## 采集告警")
        lines.append("")
        for w in payload["warnings"]:
            lines.append(f"- {_esc(w)}")
        lines.append("")

    lines.append(f"---\n生成于 {datetime.now().isoformat(timespec='seconds')} · Tesla 车机 Root 开源生态监控")
    return "\n".join(lines) + "\n"
