# Tesla Root Monitor

特斯拉车机 root 开源生态监控程序。仅采集 GitHub 公开元数据、README 与公开固件版本页面，**不执行任何利用代码、不写盘、不烧录、不连接车辆**。

## 监控范围

- 21 个核心仓库 + 16 组关键词发现查询，覆盖两条独立技术路线：
  - `udev REMOVE_CMD`（`2026.26.200.11` / `2026.26.6.5` 已验证；`2026.38.5.13` 已修复）
  - `LVM PV 元数据 → LBA0 加载器 → LBA131072 代理`（`2026.26.300.12` 报告，强布局绑定）
- 固件版本态势（notateslaapp / tessie 公开版本列表）
- 事件分级：P0 新利用路径 / 供应链风险 / 公开私钥复用；P1 新 Release / 新提交 / 星标突增 / 新固件版本；P2 描述变更等

## 运行

本仓库已配置 GitHub Actions（`.github/workflows/tesla-root-monitor.yml`）：
- 每小时第 17 分自动运行，使用内置 `GITHUB_TOKEN` 获得 5000 次/小时 API 配额
- 支持手动触发 `Run workflow`，可勾选 `full` 检查全部生态仓
- 自动提交 `state.json` 与 `reports/` 快照

本地运行：

```sh
python monitor.py --no-notify        # 增量采集
python monitor.py --baseline         # 首次建立基线（不产生告警）
python monitor.py --full --no-notify # 全量生态仓检查
```

## 可选通知

在仓库 Settings → Secrets 中配置后生效：
- `TESLA_MONITOR_SMTP_PASS`：SMTP 授权码（同时需在 `config.json` 开启邮件）
- `TESLA_MONITOR_TG_TOKEN`：Telegram Bot Token（同时需在 `config.json` 开启 Telegram）

## 合规声明

仅限自有或明确授权车辆的安全研究与生态跟踪。所有数据来自公开渠道，不含任何利用载荷、私钥或实机操作记录。
