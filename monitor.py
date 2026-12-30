#!/usr/bin/env python3
"""Tesla 车机 Root 开源生态监控：基线采集 + 增量事件检测。

只依赖 Python 标准库。设置 GITHUB_TOKEN 可提高 API 限额（未认证 60 次/小时）。
用法：
  python monitor.py --baseline          # 首次运行，建立基线，不产生“新增”噪声
  python monitor.py                     # 常规增量监控
  python monitor.py --full              # 全量仓库（含生态仓 releases/commits）
  python monitor.py --no-notify         # 只写报告不推送
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
CONFIG_PATH = BASE / "config.json"
STATE_PATH = BASE / "state.json"
SUPPLEMENT_PATH = BASE / "supplement.json"
REPORT_DIR = BASE / "reports"
LATEST_JSON = REPORT_DIR / "latest.json"
UTC = dt.timezone.utc


def now_iso() -> str:
    return dt.datetime.now(UTC).isoformat(timespec="seconds")


def parse_iso(s: str | None) -> dt.datetime | None:
    if not s:
        return None
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


class GitHubClient:
    def __init__(self, api: str, token: str | None, timeout: int = 20,
                 supplement: dict | None = None):
        self.api = api.rstrip("/")
        self.token = token
        self.timeout = timeout
        self.remaining: dict[str, int] = {"core": 60, "search": 10}
        self.warnings: list[str] = []
        self.calls = 0
        self.supplement = supplement or {}
        self.supplement_hits = 0
        self.offline = False
        self._load_rate_limit()

    def _resource(self, path: str) -> str:
        return "search" if path.startswith("/search/") else "core"

    @staticmethod
    def _cache_key(path: str, params: dict | None) -> str:
        return path + ("?" + urllib.parse.urlencode(params) if params else "")

    def _headers(self) -> dict:
        headers = {
            "User-Agent": "tesla-root-monitor/1.0",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        return headers

    def _load_rate_limit(self):
        try:
            req = urllib.request.Request(self.api + "/rate_limit", headers=self._headers())
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8", "replace"))
                for k in ("core", "search"):
                    if k in data.get("resources", {}):
                        self.remaining[k] = int(data["resources"][k]["remaining"])
        except Exception:
            pass

    def get(self, path: str, params: dict | None = None):
        resource = self._resource(path)
        key = self._cache_key(path, params)
        if key in self.supplement:
            self.supplement_hits += 1
            return self.supplement[key], {"from": "supplement"}
        if self.offline:
            return None, {"from": "offline"}
        if self.remaining.get(resource, 0) <= 1:
            self.warnings.append(f"GitHub {resource} 配额接近耗尽，跳过 GET {path}")
            return None, {}
        url = self.api + path
        if params:
            url += "?" + urllib.parse.urlencode(params)
        headers = self._headers()
        for attempt in range(2):
            req = urllib.request.Request(url, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    raw = resp.read()
                    self.calls += 1
                    rem = resp.headers.get("X-RateLimit-Remaining")
                    if rem is not None:
                        self.remaining[resource] = int(rem)
                    return json.loads(raw.decode("utf-8", "replace")), dict(resp.headers)
            except urllib.error.HTTPError as e:
                self.calls += 1
                rem = e.headers.get("X-RateLimit-Remaining")
                if rem is not None:
                    self.remaining[resource] = int(rem)
                if e.code == 404:
                    return None, {"status": 404}
                if e.code in (403, 429) and attempt == 0:
                    reset = int(e.headers.get("X-RateLimit-Reset", "0"))
                    wait = max(1.0, reset - time.time()) if reset else 3.0
                    if wait <= 65:
                        self.warnings.append(f"{resource} 限流，等待 {wait:.0f}s 后重试")
                        time.sleep(wait + 1)
                        self.remaining[resource] = 60 if resource == "core" else 10
                        continue
                self.warnings.append(f"GET {path} HTTP {e.code}")
                return None, {"status": e.code}
            except Exception as e:
                self.warnings.append(f"GET {path} 失败: {type(e).__name__}: {e}")
                return None, {}
        return None, {}


def fetch_text(url: str, timeout: int = 12) -> str:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "tesla-root-monitor/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", "replace")
    except Exception:
        return ""


def text_hits(text: str, patterns: list[str]) -> list[str]:
    low = text.lower()
    return [p for p in patterns if re.search(p, text, re.I) or p.lower() in low]


def firmware_versions(text: str, pattern: str) -> list[str]:
    return sorted(set(re.findall(pattern, text)))


def make_event(priority: str, kind: str, title: str, detail: str, url: str = "", repo: str = "") -> dict:
    return {
        "priority": priority,
        "type": kind,
        "repo": repo,
        "title": title,
        "detail": detail,
        "url": url,
        "time": now_iso(),
    }


def load_json(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def save_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def check_repo(gh: GitHubClient, cfg: dict, item: dict, prev: dict | None, baseline: bool,
               full: bool, events: list[dict]) -> dict | None:
    name = item["repo"]
    route = item.get("route", "")
    data, headers = gh.get(f"/repos/{name}")
    if data is None and headers.get("status") == 404:
        if prev and not baseline:
            events.append(make_event("P0", "repo_deleted", f"仓库已删除或转私有: {name}",
                                     "此前在监控清单内的仓库不再可访问，请核查是否删库/改私有。",
                                     f"https://github.com/{name}", name))
        return None
    if not data:
        return prev

    url = data.get("html_url", f"https://github.com/{name}")
    lic = (data.get("license") or {}).get("spdx_id") or ("UNKNOWN" if data.get("_unindexed") else "NO-LICENSE")
    pushed_source = data.get("_pushed_at_source") or "api"
    pushed_at = data.get("pushed_at") or (data.get("updated_at") if pushed_source == "updated_at" else None)
    stars = data.get("stargazers_count", 0)
    archived = bool(data.get("archived"))
    disabled = bool(data.get("disabled"))
    desc = data.get("description") or ""

    if not baseline and prev:
        if archived or disabled:
            events.append(make_event("P0", "repo_archived", f"仓库归档/停用: {name}",
                                     f"archived={archived}, disabled={disabled}", url, name))
        if prev.get("license") != lic and "UNKNOWN" not in (prev.get("license"), lic):
            restrictive = any(k.lower() in lic.lower() for k in cfg["patterns"]["license_restrictive"])
            prio = "P0" if restrictive or lic == "NO-LICENSE" else "P1"
            events.append(make_event(prio, "license_change", f"许可变更: {name} → {lic}",
                                     f"原许可: {prev.get('license')}；新许可: {lic}", url, name))
        if (prev.get("pushed_at") != pushed_at and prev.get("pushed_at")
                and pushed_at and prev.get("pushed_at_source") == pushed_source):
            events.append(make_event("P1", "repo_push", f"仓库有新推送: {name}",
                                     f"pushed_at: {prev.get('pushed_at')} → {pushed_at}", url, name))
        delta = stars - prev.get("stars", stars)
        if delta >= cfg["thresholds"]["star_surge_24h"]:
            events.append(make_event("P1", "star_surge", f"星标突增: {name} (+{delta})",
                                     f"星标 {prev.get('stars')} → {stars}", url, name))
        if prev.get("description") and desc != prev["description"]:
            events.append(make_event("P2", "description_change", f"描述变更: {name}",
                                     f"{prev['description']} → {desc}", url, name))

    state = {
        "route": route,
        "tier": item.get("tier", "ecosystem"),
        "pushed_at": pushed_at,
        "pushed_at_source": pushed_source,
        "stars": stars,
        "license": lic,
        "description": desc,
        "archived": archived,
        "disabled": disabled,
        "latest_release": prev.get("latest_release") if prev else None,
        "latest_commit": prev.get("latest_commit") if prev else None,
        "readme_firmware": prev.get("readme_firmware", []) if prev else [],
        "readme_routes": prev.get("readme_routes", []) if prev else [],
        "readme_risk": prev.get("readme_risk", []) if prev else [],
        "readme_hash": prev.get("readme_hash") if prev else None,
        "last_readme_check": prev.get("last_readme_check") if prev else None,
    }

    if item.get("tier") == "core" or full:
        rels, _ = gh.get(f"/repos/{name}/releases", {"per_page": 5})
        if isinstance(rels, list) and rels:
            tag = rels[0].get("tag_name")
            if not baseline and prev and tag and tag != prev.get("latest_release"):
                events.append(make_event("P1", "new_release", f"新版本发布: {name} {tag}",
                                         (rels[0].get("body") or "")[:280].replace("\n", " "),
                                         rels[0].get("html_url", url), name))
            state["latest_release"] = tag
        commits, _ = gh.get(f"/repos/{name}/commits", {"per_page": 3})
        if isinstance(commits, list) and commits:
            sha = commits[0].get("sha", "")[:8]
            msg_lines = (commits[0].get("commit", {}).get("message") or "").splitlines()
            msg = (msg_lines[0] if msg_lines else "")[:160]
            if not baseline and prev and sha and sha != prev.get("latest_commit"):
                events.append(make_event("P1", "new_commit", f"新提交: {name}@{sha}",
                                         msg, commits[0].get("html_url", url), name))
            state["latest_commit"] = sha

    # README 变更检查：仅在推送变化或超过刷新间隔时请求，节省 API 配额
    # 基线阶段只抓取核心仓 README，避免一次性耗尽未认证配额
    need_readme = (
        ((item.get("tier") == "core") if baseline else True)
        and (
            not prev
            or prev.get("pushed_at") != pushed_at
            or not prev.get("last_readme_check")
            or (dt.datetime.now(UTC) - parse_iso(prev["last_readme_check"])) > dt.timedelta(hours=cfg["thresholds"]["readme_refresh_hours"])
        )
    )
    if need_readme:
        readme, _ = gh.get(f"/repos/{name}/readme")
        if isinstance(readme, dict) and readme.get("content"):
            try:
                text = base64.b64decode(readme["content"]).decode("utf-8", "replace")
            except Exception:
                text = ""
            ver = firmware_versions(text, cfg["patterns"]["firmware_version"])
            routes = text_hits(text, cfg["patterns"]["new_route_p0"])
            risks = text_hits(text, cfg["patterns"]["supply_chain_risk_p0"])
            state["readme_firmware"] = ver
            state["readme_routes"] = routes
            state["readme_risk"] = risks
            if readme.get("_excerpt"):
                # 来自 GitHub 通道的关键词摘录，只用于基线，不写 hash/check 时间，
                # 下次直连 API 时会重新抓取完整 README 做精确比对
                if not baseline and prev:
                    new_ver = sorted(set(ver) - set(prev.get("readme_firmware", [])))
                    if new_ver:
                        events.append(make_event("P1", "firmware_mention", f"README 出现固件版本: {name}",
                                                 "新增版本: " + ", ".join(new_ver), url, name))
                    new_routes = sorted(set(routes) - set(prev.get("readme_routes", [])))
                    if new_routes:
                        events.append(make_event("P0", "new_exploit_route", f"出现新利用路径线索: {name}",
                                                 "命中关键词: " + ", ".join(new_routes), url, name))
                    new_risks = sorted(set(risks) - set(prev.get("readme_risk", [])))
                    if new_risks:
                        events.append(make_event("P0", "supply_chain_risk", f"供应链/许可风险词: {name}",
                                                 "命中关键词: " + ", ".join(new_risks), url, name))
                return state
            h = hashlib.sha256(text.encode()).hexdigest()
            state["readme_hash"] = h
            state["last_readme_check"] = now_iso()
            if not baseline and prev:
                new_ver = sorted(set(ver) - set(prev.get("readme_firmware", [])))
                if new_ver:
                    events.append(make_event("P1", "firmware_mention", f"README 出现固件版本: {name}",
                                             "新增版本: " + ", ".join(new_ver), url, name))
                new_routes = sorted(set(routes) - set(prev.get("readme_routes", [])))
                if new_routes:
                    events.append(make_event("P0", "new_exploit_route", f"出现新利用路径线索: {name}",
                                             "命中关键词: " + ", ".join(new_routes), url, name))
                new_risks = sorted(set(risks) - set(prev.get("readme_risk", [])))
                if new_risks:
                    events.append(make_event("P0", "supply_chain_risk", f"供应链/许可风险词: {name}",
                                             "命中关键词: " + ", ".join(new_risks), url, name))
    return state


def discover(gh: GitHubClient, cfg: dict, state: dict, baseline: bool, events: list[dict]):
    watched = {r["repo"].lower() for r in cfg["watched_repos"]}
    discovered = state.setdefault("discovered", {})
    seen_now: set[str] = set()
    min_stars = cfg["thresholds"]["discovery_min_stars"]
    surge = cfg["thresholds"]["star_surge_24h"]
    cutoff_new = dt.datetime.now(UTC) - dt.timedelta(days=45)

    throttle = 6.5 if not gh.token else 2.2
    for idx, q in enumerate(cfg["discovery_queries"]):
        if gh.remaining.get("search", 0) <= 1:
            gh.warnings.append("search 配额不足，跳过剩余发现查询")
            break
        if idx > 0 and gh._cache_key("/search/repositories", {"q": q["q"], "sort": "updated",
                                                                "order": "desc", "per_page": cfg["thresholds"]["search_per_page"]}) not in gh.supplement:
            time.sleep(throttle)
        data, _ = gh.get("/search/repositories", {"q": q["q"], "sort": "updated",
                                                  "order": "desc", "per_page": cfg["thresholds"]["search_per_page"]})
        if not isinstance(data, dict) or not isinstance(data.get("items"), list):
            continue
        for item in data["items"]:
            full = item.get("full_name", "")
            key = full.lower()
            if not full or key in watched:
                continue
            stars = item.get("stargazers_count", 0)
            created = parse_iso(item.get("created_at"))
            pushed = parse_iso(item.get("pushed_at") or item.get("updated_at"))
            if stars < min_stars or (created and created < cutoff_new and (not pushed or pushed < cutoff_new)):
                continue
            seen_now.add(key)
            url = item.get("html_url", f"https://github.com/{full}")
            pushed_val = item.get("pushed_at") or item.get("updated_at")
            prev = discovered.get(key)
            if prev is None:
                discovered[key] = {
                    "stars": stars, "route": q["route"], "query": q["q"],
                    "pushed_at": pushed_val, "created_at": item.get("created_at"),
                    "description": item.get("description") or "", "first_seen": now_iso(),
                }
                if not baseline:
                    events.append(make_event("P1", "new_project", f"发现新项目: {full} ({stars}★)",
                                             f"[{q['route']}] 查询 '{q['q']}' · {(item.get('description') or '')[:180]}",
                                             url, full))
            else:
                delta = stars - prev.get("stars", stars)
                if delta >= surge and not baseline:
                    events.append(make_event("P1", "star_surge", f"新项目星标突增: {full} (+{delta})",
                                             f"星标 {prev.get('stars')} → {stars}", url, full))
                prev.update({"stars": stars, "pushed_at": pushed_val,
                             "description": item.get("description") or ""})

    # 保留历史发现记录（最多 300 条），不因单次搜索未命中而删除
    if len(discovered) > 300:
        for k in sorted(discovered, key=lambda k: discovered[k].get("first_seen", ""))[:len(discovered) - 300]:
            discovered.pop(k, None)


def check_firmware(cfg: dict, state: dict, baseline: bool, events: list[dict]):
    fw = state.setdefault("firmware", {"versions": [], "last_check": None})
    found: set[str] = set()
    for url in cfg.get("firmware_sources", []):
        text = fetch_text(url)
        found.update(firmware_versions(text, cfg["patterns"]["firmware_version"]))
    if not found:
        return
    old = set(fw.get("versions", []))
    new = sorted(found - old)
    fw["versions"] = sorted(found)
    fw["last_check"] = now_iso()
    if new and not baseline:
        events.append(make_event("P1", "new_firmware_version", "检测到新的特斯拉固件版本",
                                 "新增: " + ", ".join(new[:20]) + (" ..." if len(new) > 20 else ""),
                                 cfg["firmware_sources"][0]))
    known = cfg.get("known_firmware", {})
    fw["known"] = known


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", action="store_true", help="首次建立基线，不产生新增告警")
    ap.add_argument("--full", action="store_true", help="对生态仓也检查 releases/commits")
    ap.add_argument("--no-notify", action="store_true", help="不发送推送")
    ap.add_argument("--supplement", action="store_true", help="使用 supplement.json 补全缓存")
    ap.add_argument("--no-supplement", action="store_true", help="忽略 supplement.json，强制走 GitHub API")
    ap.add_argument("--offline", action="store_true", help="仅使用 supplement.json，不发起 GitHub API 请求")
    ap.add_argument("--config", default=str(CONFIG_PATH))
    args = ap.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    state = load_json(STATE_PATH, {"repos": {}, "discovered": {}, "firmware": {}, "run_count": 0})
    use_supplement = (args.supplement or args.offline) and not args.no_supplement
    supplement = load_json(SUPPLEMENT_PATH, {}) if use_supplement else {}
    gh = GitHubClient(cfg["github_api"], os.environ.get("GITHUB_TOKEN"),
                      timeout=15, supplement=supplement)
    gh.offline = args.offline
    events: list[dict] = []
    started = now_iso()

    print(f"[{started}] 开始采集：{len(cfg['watched_repos'])} 个监控仓，"
          f"{len(cfg['discovery_queries'])} 组发现查询，缓存补全 {len(supplement)} 项")
    new_repos = {}
    for item in cfg["watched_repos"]:
        prev = state.get("repos", {}).get(item["repo"])
        cur = check_repo(gh, cfg, item, prev, args.baseline, args.full, events)
        if cur:
            new_repos[item["repo"]] = cur
    state["repos"] = new_repos

    discover(gh, cfg, state, args.baseline, events)
    check_firmware(cfg, state, args.baseline, events)

    state["run_count"] = state.get("run_count", 0) + 1
    state["generated_at"] = now_iso()
    state["baseline"] = args.baseline or state.get("baseline", False)
    save_json(STATE_PATH, state)

    prio_order = {"P0": 0, "P1": 1, "P2": 2}
    events.sort(key=lambda e: prio_order.get(e["priority"], 9))
    payload = {
        "generated_at": state["generated_at"],
        "baseline": args.baseline,
        "api_calls": gh.calls,
        "supplement_hits": gh.supplement_hits,
        "rate_limit_remaining": gh.remaining.get("core"),
        "rate_limit_search": gh.remaining.get("search"),
        "watched_count": len(new_repos),
        "discovered_count": len(state.get("discovered", {})),
        "events": events,
        "warnings": gh.warnings,
        "state": state,
    }
    save_json(LATEST_JSON, payload)

    import report
    md = report.render(payload, cfg)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M")
    (REPORT_DIR / f"report-{stamp}.md").write_text(md, encoding="utf-8")
    (REPORT_DIR / "latest.md").write_text(md, encoding="utf-8")

    print(f"完成：API 请求 {gh.calls} 次，缓存补全 {gh.supplement_hits} 次，"
          f"剩余配额 {gh.remaining}，事件 {len(events)} 条，告警 "
          + "/".join(f"{p}:{sum(1 for e in events if e['priority'] == p)}" for p in ("P0", "P1", "P2")))
    for w in gh.warnings:
        print("  WARN:", w)

    if not args.no_notify and not args.baseline and events:
        import notify
        notify.dispatch(payload, cfg)
    return 0


if __name__ == "__main__":
    sys.exit(main())
