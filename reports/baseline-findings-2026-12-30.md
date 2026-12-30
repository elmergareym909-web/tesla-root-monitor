# Tesla 车机 Root 开源生态监控 · 首轮完整基线结论

- 基线时间：2026-12-30（UTC 13:49 / 北京时间 21:49）
- 采集方式：GitHub REST API 未认证核心配额耗尽（剩余 1/60），改用已连接的 GitHub 通道采集并生成 `supplement.json` 离线补全缓存；本轮直连 API 请求 0 次，缓存补全 52 项，0 告警。
- 覆盖范围：**21 个核心/生态监控仓** + **16 组关键词发现查询** + 2 个固件版本源；累计发现 **10 个**符合筛选条件的新项目，固件源抓取到 774 个版本字符串。
- 机器可读基线：`state.json`、`reports/latest.json`、`reports/latest.md`；增量自检 0 误报。

## 1. 生态路线图谱（三条独立主线）

| 路线 | 触发机理 | 代表仓库 | 固件状态 |
|---|---|---|---|
| `udev-REMOVE_CMD` | U 盘整盘 `N-2` 扇区写入 512B Intel ISM 负载 → `libblkid` 解析出 `E:REMOVE_CMD` → 旧版 `50-udev-default.rules` 在 remove 事件以 UID 0 执行 | `Kaiser-DMr/Tesla-CMD`、`Kaiser-DMr/Tesla-USB-Root`（368★）、`SZK01010101010101/tesla-rootssh`（264★）、`981773252/tesla-usb-root-mark-panel`（20★）、`AfeiFun/TslaRoot`（33★） | `2026.26.200.11` / `2026.26.6.5` 已验证；`2026.26.300.12` 已移除钩子；`2026.38.5.13` 上游确认修复 |
| `LVM-PV`（独立路线） | ESP32-S3 USB-MSC 伪装 128MiB 盘 → `B_66030` 恶意 PV 元数据 → `69-dm-lvm.rules` 以 root 调用 `lvm pvscan` → VG 元数据堆越界写 → 执行 PV 扇区 0 加载器 → LBA 131072 代理 / `ssh_agent` / `revwatch` | `rapRabbit/esp32-lvm-gadget`（48★，源头）、`Kaiser-DMr/esp32-lvm-gadget-static-analysis`（19★，静态分析）、用户本地 `TeslaCarManager-Kit` | `2026.26.300.12` 有单次自述成功证据；**不受 `2026.38.5.13` 修复影响**，但强版本绑定 |
| 固件补丁 / 免 root 应用面 | 直接改 `libQtCarGUI` / `libQtCarVAPI` / `QtCarServer` 字节，或走 PlaidBox 纯 Chromium 应用商店 | `jiahao2333/PlaidBox`（152★，AGPL-3.0）、`ZZctines/tesla-infoz-*` 系列（10+ 仓）、`DooperJ/MCU2-CarPlay`（95★）、`UnmetDecade/AllPlay`（51★） | 依赖已取得 root 或官方控制面入口；与 root 路线互为上下游 |

## 2. 本轮新增的关键发现

1. **`rapRabbit/esp32-lvm-gadget`（48★ / 40 forks，2026-12-30 新建）**：LVM 路线的上游实操仓。使用 Waveshare ESP32-S3-RS485-CAN，虚拟 128MiB 磁盘仅 15 个非零扇区（LBA 0 / LBA 1 `LABELONE` / LBA 8..20 MDA），Wi-Fi SoftAP `lvm-gadget` / `lvmtest123` 提供 `/`、`/events`、`/marker` 遥测，用于判断真机卡在 udev 触发、LVM 版本还是堆布局。已纳入核心监控。
2. **`Kaiser-DMr/esp32-lvm-gadget-static-analysis`（19★，2026-12-30 新建）**：完整静态报告，证实 LVM 路线约束为「B 布局 + `cmd->filter` 偏移 `0x66030` + 32 个 udev 环境变量（内核 5.4 无 `DISKSEQ`）+ lvm2 2.03.31」；真车证据为单次、自述、截断的 marker 回读 `uid=0(root)`，**agent 版端到端成功无随包证据**；明确「无鉴权 root 通道：Wi-Fi 口令写死 `lvmtest123`、HTTP 明文、GET 即可下发命令」。已纳入核心监控。
3. **`981773252/tesla-usb-root-mark-panel`（20★）**：基于 `Tesla-USB-Root` 的 Windows/macOS 一键面板，实车验证覆盖 INFOZ `2026.26.200.11`；内置 11 类功能补丁、跨固件偏移重定位器、AI 刷机助手。README 含微信赞赏码与「赞助token持久更新开源」字样。已纳入核心监控。
4. **`jiahao2333/PlaidBox`（152★，AGPL-3.0）**：Zero-Patch Pure-Chromium AppStore & Self-Hosted Control Plane，是免 root 应用生态的关键节点，最新 Release `v2.9.2`。已纳入核心监控。
5. **`ZZctines` 补丁仓集群**：本轮发现 10 个 INFOZ 2026.26.200.11 二进制补丁仓（FSD 控制权 45★、智能召唤 25★、车道平滑 23★、驱动器模式 20★、ODIN 弱化 18★ 等），已在发现列表中持续跟踪。
6. **`baicyber/tesla-sentry-root`（2★）**：宣称「车机真实 U 盘只读在线播放器 + frp 公网穿透」，属公网穿透类供应链风险观察对象（当前低于 5★ 阈值，未入发现表）。

## 3. 风险标记（基线已命中）

| 仓库 | 命中风险词 | 说明 |
|---|---|---|
| `Kaiser-DMr/Tesla-USB-Root` | `NO CLAUDE`、`MITNC` | 采用 MITNC-1.0（排除 Anthropic 的 source-available 许可，非 OSI 开源）；反向 SSH 服务监听 `0.0.0.0:2222`；README 明确 Root SSH 通道未在真车验证 |
| `981773252/tesla-usb-root-mark-panel` | `赞赏`、`赞助token` | 微信赞赏与「赞助token持久更新开源」字样；提供一键安装器与未签名 `.bat`/`.dmg`，存在分发渠道风险 |
| `Kaiser-DMr/esp32-lvm-gadget-static-analysis` | `CC BY-NC-SA`、`无鉴权` | 非商业许可；记录 LVM 路线无鉴权明文 HTTP root 通道与盲打堆越界导致 `pvscan` 崩溃的风险 |
| `SZK01010101010101/tesla-rootssh` / 用户工具包 | （包内核验） | 复用公开示例 SSH 私钥 `id_tesla` / `id_rev` / `host_rev_key`；硬编码 `REV_HOSTS`；`StrictHostKeyChecking=no`；EXE 未验签 |

## 4. 固件态势与判断

- `2026.26.200.11`、`2026.26.6.5`：udev `REMOVE_CMD` 路径已验证。
- `2026.26.300.12`：udev 钩子已移除，但 LVM PV 路线有实机报告（强版本绑定）。
- `2026.38.5.13`：上游确认修复 udev 命令执行路径；**不等于 LVM 路线失效**。
- 固件源已出现 `2026.44.x` / `2026.45.x` / `2026.46.3.2` 等更新版本，新版本下两条 root 路径均需重新核验；后续监控将自动抓取新版本并推送 P1 告警。

## 5. 运行状态与生产化建议

- 监控程序：`monitor.py`（Python 标准库）、`report.py`、`notify.py`、`config.json`、`supplement.json`、`build_supplement.py`。
- 部署模板：`deploy/github-action.yml`（每小时 cron + `secrets.GITHUB_TOKEN`）、`deploy/cron.example`（本地每小时核心监控 + 每日 09:30 `--full`）。
- `supplement.json` **仅在显式 `--supplement` / `--offline` 时启用**，生产定时任务始终走实时 GitHub API，避免缓存遮蔽新事件。
- 通知通道当前关闭；如需邮件/Telegram，设置 `TESLA_MONITOR_SMTP_PASS` 或 `TESLA_MONITOR_TG_TOKEN` 并在 `config.json` 开启对应 `enabled`。
- 尚无 `GITHUB_TOKEN` 时，可每约 50 分钟待未认证配额重置后运行 `python monitor.py --no-notify`；配置 Token 或部署 GitHub Actions 后配额可提升至 5000 次/小时。

> 合规边界：仅监控公开仓库元数据与 README，不执行任何利用代码、不触碰真实车辆；实机研究限自有或明确授权车辆、驻车环境。
