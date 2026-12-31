# Tesla 车机 Root 开源生态 · 增量监控报告

- 生成时间：2026-12-31T05:04:55+00:00
- 监控仓库：22 个；累计发现：11 个
- GitHub API 请求：63 次；GitHub 通道缓存补全：0 次；剩余配额：4981
- 事件统计：P0 0 · P1 3 · P2 0

## P1 · 重要变化

| 类型 | 对象 | 标题 | 详情 |
|---|---|---|---|
| repo_push | SZK01010101010101/tesla-rootssh | [仓库有新推送: SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | pushed_at: 2026-12-31T02:34:06Z → 2026-12-31T04:47:39Z |
| new_release | SZK01010101010101/tesla-rootssh | [新版本发布: SZK01010101010101/tesla-rootssh v1.1.10](https://github.com/SZK01010101010101/tesla-rootssh/releases/tag/v1.1.10) | 修复社区报的「❌ LVM 写盘失败：读不到设备几何信息（/dev/disk4）（进程 euid=0）」： - DiskWriter.geometry 现在依次试三条路并把每条 errno 带出来：open 双节点(/dev/rdiskN 与 /dev/diskN)+DKIOC ioctl → IOKit 读 IOMedia 的 Size/BlockSize（**不 open 节点**，TCC 拒 open 也能拿容量）→ diskuti |
| new_commit | SZK01010101010101/tesla-rootssh | [新提交: SZK01010101010101/tesla-rootssh@78169bf9](https://github.com/SZK01010101010101/tesla-rootssh/commit/78169bf90b7a37ed77f652992bbbcce45face648) | mac 写盘：几何信息三路回退（ioctl 双节点 → IOKit → diskutil）+ 诊断带 errno |

## 核心仓库快照

| 仓库 | 路线 | 星标 | 许可 | 最新版本 | 最新提交 | 最近推送 |
|---|---|---:|---|---|---|---|
| [Kaiser-DMr/Tesla-USB-Root](https://github.com/Kaiser-DMr/Tesla-USB-Root) | udev-REMOVE_CMD | 436 | NOASSERTION | v1.0.5 | c1b4c1b4 | 2026-12-30 |
| [SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | udev-REMOVE_CMD | 390 | NO-LICENSE | v1.1.10 | 78169bf9 | 2026-12-31 |
| [XiaoMiku01/allplay-tesla](https://github.com/XiaoMiku01/allplay-tesla) | root-dependent | 254 | MIT | - | 37a2c252 | 2026-12-31 |
| [jiahao2333/PlaidBox](https://github.com/jiahao2333/PlaidBox) | no-root-alternative | 183 | AGPL-3.0 | v2.9.2 | ebf95aad | 2026-12-29 |
| [Bruce-Ming/tesla-infoz-usb-lvm-root](https://github.com/Bruce-Ming/tesla-infoz-usb-lvm-root) | LVM-PV | 86 | MIT | v1.0.0 | 0df91f00 | 2026-12-31 |
| [rapRabbit/esp32-lvm-gadget](https://github.com/rapRabbit/esp32-lvm-gadget) | LVM-PV | 72 | NO-LICENSE | - | 4ab7ead8 | 2026-12-30 |
| [AfeiFun/TslaRoot](https://github.com/AfeiFun/TslaRoot) | udev-REMOVE_CMD | 37 | MIT | - | 94236fbe | 2026-12-28 |
| [Kaiser-DMr/esp32-lvm-gadget-static-analysis](https://github.com/Kaiser-DMr/esp32-lvm-gadget-static-analysis) | LVM-PV | 34 | NOASSERTION | - | 56348050 | 2026-12-30 |
| [981773252/tesla-usb-root-mark-panel](https://github.com/981773252/tesla-usb-root-mark-panel) | udev-REMOVE_CMD | 26 | NOASSERTION | v1.0.9 | 1b1912fb | 2026-12-30 |
| [AfeiFun/MCU2-CarPlay](https://github.com/AfeiFun/MCU2-CarPlay) | root-dependent | 22 | GPL-3.0 | - | 3f905340 | 2026-12-28 |
| [Kaiser-DMr/Tesla-CMD](https://github.com/Kaiser-DMr/Tesla-CMD) | udev-REMOVE_CMD | 12 | NO-LICENSE | - | f145a7f2 | 2026-12-17 |
| [zhygyy/MCU2-CarPlay](https://github.com/zhygyy/MCU2-CarPlay) | root-dependent | 10 | GPL-3.0 | - | aeba6fbd | 2026-12-26 |
| [jnuyens/freedomev](https://github.com/jnuyens/freedomev) | mcu1-historical | 202 | GPL-3.0 | - | - | 2019-12-01 |
| [cn0xroot/Tesla_OS_On_QEMU](https://github.com/cn0xroot/Tesla_OS_On_QEMU) | firmware-research | 183 | GPL-3.0 | - | - | 2026-11-16 |
| [yizhixiaoheigou/DashPlay](https://github.com/yizhixiaoheigou/DashPlay) | no-root-alternative | 123 | GPL-3.0 | - | - | 2026-11-13 |
| [DooperJ/MCU2-CarPlay](https://github.com/DooperJ/MCU2-CarPlay) | root-dependent | 118 | GPL-3.0 | - | - | 2026-12-30 |
| [derrickyau9/tsla-infotainment-lab](https://github.com/derrickyau9/tsla-infotainment-lab) | firmware-research | 67 | MIT | - | - | 2026-12-19 |
| [UnmetDecade/AllPlay](https://github.com/UnmetDecade/AllPlay) | upstream-dependency | 51 | GPL-3.0 | - | - | 2026-11-15 |
| [AnalyticETH/tesla-security-research](https://github.com/AnalyticETH/tesla-security-research) | cve-research | 17 | MIT | - | - | 2026-05-31 |
| [LukeNL/tesla-mcu1-u-boot](https://github.com/LukeNL/tesla-mcu1-u-boot) | mcu1-historical | 11 | NOASSERTION | - | - | 2026-02-12 |
| [AfeiFun/MCU2-Hongguo](https://github.com/AfeiFun/MCU2-Hongguo) | root-dependent | 8 | GPL-3.0 | - | - | 2026-12-28 |
| [Jagganaut/tesla](https://github.com/Jagganaut/tesla) | mcu1-historical | 0 | GPL-3.0 | - | - | 2020-05-15 |

## 关键词发现的新项目（按星标 Top 25）

| 仓库 | 路线 | 星标 | 首次发现 | 描述 |
|---|---|---:|---|---|
| [zzctines/tesla-infoz-fsd-control](https://github.com/zzctines/tesla-infoz-fsd-control) | firmware-specific | 46 | 2026-12-30 | Tesla INFOZ 2026.26.200.11 - open FSD control authority (libQtCarGUI patch) |
| [bruce-ming/tesla-infoz-usb-lvm-root](https://github.com/bruce-ming/tesla-infoz-usb-lvm-root) | firmware-specific | 27 | 2026-12-30 | Tesla INFOZ (2026.26.300.12) USB LVM root research + offline PlaidBox installer tooling |
| [zzctines/tesla-infoz-smart-summon-utils](https://github.com/zzctines/tesla-infoz-smart-summon-utils) | firmware-patch | 25 | 2026-12-30 | Tesla INFOZ - smart summon 1000m leash + config-change no auto-restart (GUI/Utils patch) |
| [zzctines/lane-smooth-tesla](https://github.com/zzctines/lane-smooth-tesla) | firmware-specific | 23 | 2026-12-30 | Lane smooth visual patch (libApVizGodot + ap_visualization.zip) for Tesla INFOZ 2026.26.200.11 |
| [zzctines/tesla-infoz-drive-modes-tlssc](https://github.com/zzctines/tesla-infoz-drive-modes-tlssc) | firmware-patch | 21 | 2026-12-30 | Tesla INFOZ - acceleration modes / traction slider / TLSSC / auto shift / AP speed limit / USS ten-zone (GUI+VAPI patch) |
| [zzctines/tesla-infoz-no-elon-odin](https://github.com/zzctines/tesla-infoz-no-elon-odin) | firmware-patch | 20 | 2026-12-30 | Tesla INFOZ - disable 17 background services (stub) and weaken odin remote execution surface |
| [kumamotox/tesla-wifi-hotspot-plaidbox](https://github.com/kumamotox/tesla-wifi-hotspot-plaidbox) | firmware-patch | 16 | 2026-12-30 | Tesla INFOZ PlaidBox L4 app: in-car WiFi hotspot with custom SSID/WPA2 password and built-in 4G sharing |
| [zzctines/tesla-infoz-theater-video](https://github.com/zzctines/tesla-infoz-theater-video) | firmware-patch | 12 | 2026-12-30 | Tesla INFOZ - theater app / all-gear video / in-gear fullscreen / Boombox (libQtCarGUI patch) |
| [zzctines/tesla-infoz-ota-hide](https://github.com/zzctines/tesla-infoz-ota-hide) | firmware-patch | 11 | 2026-12-30 | Tesla INFOZ - block OTA install and hide update popups/icons (libQtCarGUI patch) |
| [zzctines/tesla-infoz-vent-intro](https://github.com/zzctines/tesla-infoz-vent-intro) | firmware-patch | 11 | 2026-12-30 | Tesla INFOZ - passenger vent shutoff and welcome intro (libQtCarGUI patch) |
| [zzctines/tesla-infoz-webcam-unlock](https://github.com/zzctines/tesla-infoz-webcam-unlock) | firmware-specific | 7 | 2026-12-30 | Tesla Model 3 Intel MCU (INFOZ 2026.26.200.11) remote camera unlock: libQtCarGUI/libQtCarVAPI/QtCarServer byte patches |

## 固件版本态势

| 分类 | 版本 |
|---|---|
| 已验证存在 udev REMOVE_CMD 路径 | 2026.26.200.11, 2026.26.6.5 |
| 已移除 udev REMOVE_CMD 钩子 | 2026.26.300.12 |
| 上游确认修复 udev 路径 | 2026.38.5.13 |
| LVM PV 路径有实机报告 | 2026.26.300.12 |
| 固件源最新抓取到的版本（2026-12-31） | 2026.44.25.6, 2026.44.25.7, 2026.44.25.8, 2026.44.25.9, 2026.44.26, 2026.44.3.1, 2026.44.3.2, 2026.45.100, 2026.45.100.1, 2026.45.25.2, 2026.45.3.1, 2026.46.3.2 |

> 关键点：`2026.38.5.13` 仅修复了 udev `REMOVE_CMD` 路径；LVM 恶意 PV 元数据 → LBA0 加载器 → LBA131072 代理是独立技术路线，需分别跟踪。

> LVM 路线约束：B_66030（B 布局 / cmd->filter 偏移 0x66030 / 32 个 udev 环境变量 / lvm2 2.03.31 / 内核 5.4 无 DISKSEQ）；证据：单次、自述、截断的真车 marker 证据（uid=0(root)）；agent 版端到端成功无随包证据。

## 风险与合规提示

- 仅用于自有或明确授权车辆、驻车环境；Root 可能影响保修与车辆功能。
- 严格区分「研究监控」与「实机操作」；本报告只采集公开仓库元数据与 README，不执行任何利用代码。
- 关注两类供应链风险：公开示例 SSH 私钥被复用、以及仓库新增卡密/联网激活或改为非 OSI 许可。

---
生成于 2026-12-31T05:04:55 · Tesla 车机 Root 开源生态监控
