# Tesla 车机 Root 开源生态 · 增量监控报告

- 生成时间：2026-12-31T15:56:39+00:00
- 监控仓库：22 个；累计发现：13 个
- GitHub API 请求：64 次；GitHub 通道缓存补全：0 次；剩余配额：4980
- 事件统计：P0 0 · P1 5 · P2 0

## P1 · 重要变化

| 类型 | 对象 | 标题 | 详情 |
|---|---|---|---|
| repo_push | SZK01010101010101/tesla-rootssh | [仓库有新推送: SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | pushed_at: 2026-12-31T13:31:48Z → 2026-12-31T15:25:29Z |
| new_release | SZK01010101010101/tesla-rootssh | [新版本发布: SZK01010101010101/tesla-rootssh v1.1.11](https://github.com/SZK01010101010101/tesla-rootssh/releases/tag/v1.1.11) | **密钥变更（必读）**：仓库 / 发布物不再携带 `id_tesla` / `id_rev` / `host_rev_key`，改由本机首次运行时 `sshkey.py` 用 `ssh-keygen -t ed25519` 生成（mac `~/Library/Application Support/TeslaRootSSH/ssh/`，win `%APPDATA%\TeslaRootSSH\ssh\`），下发给车机的只有公钥 + 新的 |
| new_commit | SZK01010101010101/tesla-rootssh | [新提交: SZK01010101010101/tesla-rootssh@d245ffa3](https://github.com/SZK01010101010101/tesla-rootssh/commit/d245ffa3c4b3b395f732d6e194a021d7c473e70f) | sign.sh 加可执行位（git 里是 100644，克隆后 build.sh 找不到可执行文件会退回 ad-hoc 签名、TCC 授权每次更新都失效） |
| repo_push | jiahao2333/PlaidBox | [仓库有新推送: jiahao2333/PlaidBox](https://github.com/jiahao2333/PlaidBox) | pushed_at: 2026-12-29T07:52:24Z → 2026-12-31T15:44:04Z |
| new_commit | jiahao2333/PlaidBox | [新提交: jiahao2333/PlaidBox@7ebac3cf](https://github.com/jiahao2333/PlaidBox/commit/7ebac3cf8eb165e19ee148f186927fd72cc5a471) | feat(core): v2.10.0 silent background self-update, zh/en i18n, Intel mrb->ice profile & USB PLAIDBOX_RESET recovery (#4, #6) |

## 核心仓库快照

| 仓库 | 路线 | 星标 | 许可 | 最新版本 | 最新提交 | 最近推送 |
|---|---|---:|---|---|---|---|
| [SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | udev-REMOVE_CMD | 536 | NO-LICENSE | v1.1.11 | d245ffa3 | 2026-12-31 |
| [Kaiser-DMr/Tesla-USB-Root](https://github.com/Kaiser-DMr/Tesla-USB-Root) | udev-REMOVE_CMD | 478 | NOASSERTION | v1.0.5 | c1b4c1b4 | 2026-12-30 |
| [XiaoMiku01/allplay-tesla](https://github.com/XiaoMiku01/allplay-tesla) | root-dependent | 276 | MIT | - | 37a2c252 | 2026-12-31 |
| [jiahao2333/PlaidBox](https://github.com/jiahao2333/PlaidBox) | no-root-alternative | 206 | AGPL-3.0 | v2.9.2 | 7ebac3cf | 2026-12-31 |
| [Bruce-Ming/tesla-infoz-usb-lvm-root](https://github.com/Bruce-Ming/tesla-infoz-usb-lvm-root) | LVM-PV | 155 | MIT | v1.0.0 | 06c3183f | 2026-12-31 |
| [rapRabbit/esp32-lvm-gadget](https://github.com/rapRabbit/esp32-lvm-gadget) | LVM-PV | 71 | NO-LICENSE | - | 4ab7ead8 | 2026-12-30 |
| [AfeiFun/TslaRoot](https://github.com/AfeiFun/TslaRoot) | udev-REMOVE_CMD | 40 | MIT | - | 94236fbe | 2026-12-28 |
| [981773252/tesla-usb-root-mark-panel](https://github.com/981773252/tesla-usb-root-mark-panel) | udev-REMOVE_CMD | 39 | NOASSERTION | v1.0.10 | 2ea9bd53 | 2026-12-31 |
| [Kaiser-DMr/esp32-lvm-gadget-static-analysis](https://github.com/Kaiser-DMr/esp32-lvm-gadget-static-analysis) | LVM-PV | 37 | NOASSERTION | - | 56348050 | 2026-12-30 |
| [AfeiFun/MCU2-CarPlay](https://github.com/AfeiFun/MCU2-CarPlay) | root-dependent | 28 | GPL-3.0 | - | bd496a1d | 2026-12-31 |
| [Kaiser-DMr/Tesla-CMD](https://github.com/Kaiser-DMr/Tesla-CMD) | udev-REMOVE_CMD | 12 | NO-LICENSE | - | f145a7f2 | 2026-12-17 |
| [zhygyy/MCU2-CarPlay](https://github.com/zhygyy/MCU2-CarPlay) | root-dependent | 10 | GPL-3.0 | - | aeba6fbd | 2026-12-26 |
| [jnuyens/freedomev](https://github.com/jnuyens/freedomev) | mcu1-historical | 202 | GPL-3.0 | - | - | 2019-12-01 |
| [cn0xroot/Tesla_OS_On_QEMU](https://github.com/cn0xroot/Tesla_OS_On_QEMU) | firmware-research | 183 | GPL-3.0 | - | - | 2026-11-16 |
| [DooperJ/MCU2-CarPlay](https://github.com/DooperJ/MCU2-CarPlay) | root-dependent | 130 | GPL-3.0 | - | - | 2026-12-30 |
| [yizhixiaoheigou/DashPlay](https://github.com/yizhixiaoheigou/DashPlay) | no-root-alternative | 123 | GPL-3.0 | - | - | 2026-11-13 |
| [derrickyau9/tsla-infotainment-lab](https://github.com/derrickyau9/tsla-infotainment-lab) | firmware-research | 69 | MIT | - | - | 2026-12-19 |
| [UnmetDecade/AllPlay](https://github.com/UnmetDecade/AllPlay) | upstream-dependency | 51 | GPL-3.0 | - | - | 2026-11-15 |
| [AnalyticETH/tesla-security-research](https://github.com/AnalyticETH/tesla-security-research) | cve-research | 17 | MIT | - | - | 2026-05-31 |
| [LukeNL/tesla-mcu1-u-boot](https://github.com/LukeNL/tesla-mcu1-u-boot) | mcu1-historical | 11 | NOASSERTION | - | - | 2026-02-12 |
| [AfeiFun/MCU2-Hongguo](https://github.com/AfeiFun/MCU2-Hongguo) | root-dependent | 8 | GPL-3.0 | - | - | 2026-12-28 |
| [Jagganaut/tesla](https://github.com/Jagganaut/tesla) | mcu1-historical | 0 | GPL-3.0 | - | - | 2020-05-15 |

## 关键词发现的新项目（按星标 Top 25）

| 仓库 | 路线 | 星标 | 首次发现 | 描述 |
|---|---|---:|---|---|
| [981773252/tesla-usb-autoinstall](https://github.com/981773252/tesla-usb-autoinstall) | firmware-specific | 65 | 2026-12-31 | Tesla 离线安装盘制作工具（PlaidBox 改装车机 · 一键自动安装）：旧固件 2026.26.200.11 N-2 扇区方式 + 新固件 2026.26.300.12 LVM 触发方式，Windows/macOS 双击启动、全程离 |
| [zzctines/tesla-infoz-fsd-control](https://github.com/zzctines/tesla-infoz-fsd-control) | firmware-specific | 51 | 2026-12-30 | Tesla INFOZ 2026.26.200.11 - open FSD control authority (libQtCarGUI patch) |
| [bruce-ming/tesla-infoz-usb-lvm-root](https://github.com/bruce-ming/tesla-infoz-usb-lvm-root) | firmware-specific | 27 | 2026-12-30 | Tesla INFOZ (2026.26.300.12) USB LVM root research + offline PlaidBox installer tooling |
| [zzctines/tesla-infoz-smart-summon-utils](https://github.com/zzctines/tesla-infoz-smart-summon-utils) | firmware-patch | 26 | 2026-12-30 | Tesla INFOZ - smart summon 1000m leash + config-change no auto-restart (GUI/Utils patch) |
| [zzctines/tesla-infoz-drive-modes-tlssc](https://github.com/zzctines/tesla-infoz-drive-modes-tlssc) | firmware-patch | 25 | 2026-12-30 | Tesla INFOZ - acceleration modes / traction slider / TLSSC / auto shift / AP speed limit / USS ten-zone (GUI+VAPI patch) |
| [zzctines/lane-smooth-tesla](https://github.com/zzctines/lane-smooth-tesla) | firmware-specific | 23 | 2026-12-30 | Lane smooth visual patch (libApVizGodot + ap_visualization.zip) for Tesla INFOZ 2026.26.200.11 |
| [zzctines/tesla-infoz-no-elon-odin](https://github.com/zzctines/tesla-infoz-no-elon-odin) | firmware-patch | 20 | 2026-12-30 | Tesla INFOZ - disable 17 background services (stub) and weaken odin remote execution surface |
| [kumamotox/tesla-wifi-hotspot-plaidbox](https://github.com/kumamotox/tesla-wifi-hotspot-plaidbox) | firmware-patch | 18 | 2026-12-30 | Tesla INFOZ PlaidBox L4 app: in-car WiFi hotspot with custom SSID/WPA2 password and built-in 4G sharing |
| [zzctines/tesla-infoz-theater-video](https://github.com/zzctines/tesla-infoz-theater-video) | firmware-patch | 13 | 2026-12-30 | Tesla INFOZ - theater app / all-gear video / in-gear fullscreen / Boombox (libQtCarGUI patch) |
| [zzctines/tesla-infoz-ota-hide](https://github.com/zzctines/tesla-infoz-ota-hide) | firmware-patch | 11 | 2026-12-30 | Tesla INFOZ - block OTA install and hide update popups/icons (libQtCarGUI patch) |
| [zzctines/tesla-infoz-vent-intro](https://github.com/zzctines/tesla-infoz-vent-intro) | firmware-patch | 11 | 2026-12-30 | Tesla INFOZ - passenger vent shutoff and welcome intro (libQtCarGUI patch) |
| [zzctines/tesla-infoz-webcam-unlock](https://github.com/zzctines/tesla-infoz-webcam-unlock) | firmware-specific | 8 | 2026-12-30 | Tesla Model 3 Intel MCU (INFOZ 2026.26.200.11) remote camera unlock: libQtCarGUI/libQtCarVAPI/QtCarServer byte patches |
| [zeenwee/tesla-root-300](https://github.com/zeenwee/tesla-root-300) | LVM-PV | 5 | 2026-12-31 | ESP32-S3 USB LVM gadget for Tesla 2026.26.300.x (INFOZ): auto root -> SSH reverse tunnel -> PlaidBox; Wi-Fi scan/connect |

## 固件版本态势

| 分类 | 版本 |
|---|---|
| 已验证存在 udev REMOVE_CMD 路径 | 2026.26.200.11, 2026.26.6.5 |
| 已移除 udev REMOVE_CMD 钩子 | 2026.26.300.12 |
| 上游确认修复 udev 路径 | 2026.38.5.13 |
| LVM PV 路径有实机报告 | 2026.26.300.12 |
| 固件源最新抓取到的版本（2026-12-31） | 2026.44.25.7, 2026.44.25.8, 2026.44.25.9, 2026.44.26, 2026.44.3.1, 2026.44.3.2, 2026.45.100, 2026.45.100.1, 2026.45.25.2, 2026.45.3.1, 2026.46.25.4, 2026.46.3.2 |

> 关键点：`2026.38.5.13` 仅修复了 udev `REMOVE_CMD` 路径；LVM 恶意 PV 元数据 → LBA0 加载器 → LBA131072 代理是独立技术路线，需分别跟踪。

> LVM 路线约束：B_66030（B 布局 / cmd->filter 偏移 0x66030 / 32 个 udev 环境变量 / lvm2 2.03.31 / 内核 5.4 无 DISKSEQ）；证据：单次、自述、截断的真车 marker 证据（uid=0(root)）；agent 版端到端成功无随包证据。

## 风险与合规提示

- 仅用于自有或明确授权车辆、驻车环境；Root 可能影响保修与车辆功能。
- 严格区分「研究监控」与「实机操作」；本报告只采集公开仓库元数据与 README，不执行任何利用代码。
- 关注两类供应链风险：公开示例 SSH 私钥被复用、以及仓库新增卡密/联网激活或改为非 OSI 许可。

---
生成于 2026-12-31T15:56:39 · Tesla 车机 Root 开源生态监控
