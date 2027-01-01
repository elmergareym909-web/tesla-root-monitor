# Tesla 车机 Root 开源生态 · 增量监控报告

- 生成时间：2027-01-01T07:23:55+00:00
- 监控仓库：22 个；累计发现：16 个
- GitHub API 请求：65 次；GitHub 通道缓存补全：0 次；剩余配额：4978
- 事件统计：P0 0 · P1 6 · P2 0

## P1 · 重要变化

| 类型 | 对象 | 标题 | 详情 |
|---|---|---|---|
| repo_push | SZK01010101010101/tesla-rootssh | [仓库有新推送: SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | pushed_at: 2026-12-31T15:25:29Z → 2027-01-01T06:16:05Z |
| new_release | SZK01010101010101/tesla-rootssh | [新版本发布: SZK01010101010101/tesla-rootssh v1.1.12](https://github.com/SZK01010101010101/tesla-rootssh/releases/tag/v1.1.12) | **修复（升级必看）** - **#46 装完新版连不上 2200**：`rev_ssh_server.py` 改为比对 `key.public_data`（wire 上的公钥不带注释），不再拿 `export_public_key()` 文本逐字节比 —— 本机 `sshkey.py -C id_rev` 生成的公钥带 `id_rev` 注释，旧写法恒 False。mac / win 同步。 - **#48 / #47 / #45 / |
| new_commit | SZK01010101010101/tesla-rootssh | [新提交: SZK01010101010101/tesla-rootssh@8e36186a](https://github.com/SZK01010101010101/tesla-rootssh/commit/8e36186ad43ebd91559f8ceb5896a759e387a41e) | 修 #46 / #47 / #48 连环：公钥比对去注释、summon 旧 1000m 兼容、哨兵叠层与 noelon 旧桩清理 |
| repo_push | 981773252/tesla-usb-root-mark-panel | [仓库有新推送: 981773252/tesla-usb-root-mark-panel](https://github.com/981773252/tesla-usb-root-mark-panel) | pushed_at: 2026-12-31T13:36:54Z → 2027-01-01T07:18:45Z |
| new_release | 981773252/tesla-usb-root-mark-panel | [新版本发布: 981773252/tesla-usb-root-mark-panel v1.0.15](https://github.com/981773252/tesla-usb-root-mark-panel/releases/tag/v1.0.15) | # Tesla Mark Panel v1.0.15 · EAP 启用/豆包启用加二次确认（在线工具同步更新）  ## 更新内容 - **「启用 EAP」加二次确认弹窗**（③ 应用与快捷开关 / ⑥ Mark 优化 两处共用）：点「启用 EAP」先弹确认框，说明会写 sdv 开关、起 eap-keepalive 常驻（每 5 秒核对 VAPI_autopilot 被抹回会自动重写）、在 `/home/tesla/fixip.sh` 挂 |
| new_commit | 981773252/tesla-usb-root-mark-panel | [新提交: 981773252/tesla-usb-root-mark-panel@f55b2a17](https://github.com/981773252/tesla-usb-root-mark-panel/commit/f55b2a175c367c95ff0e19812c0afc13ae75eab4) | v1.0.15: EAP 启用 / 豆包启用加二次确认（Mark 优化页与 EAP 辅助同步） |

## 核心仓库快照

| 仓库 | 路线 | 星标 | 许可 | 最新版本 | 最新提交 | 最近推送 |
|---|---|---:|---|---|---|---|
| [SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | udev-REMOVE_CMD | 650 | NO-LICENSE | v1.1.12 | 8e36186a | 2027-01-01 |
| [Kaiser-DMr/Tesla-USB-Root](https://github.com/Kaiser-DMr/Tesla-USB-Root) | udev-REMOVE_CMD | 506 | NOASSERTION | v1.0.5 | c1b4c1b4 | 2026-12-30 |
| [XiaoMiku01/allplay-tesla](https://github.com/XiaoMiku01/allplay-tesla) | root-dependent | 292 | MIT | - | 37a2c252 | 2026-12-31 |
| [jiahao2333/PlaidBox](https://github.com/jiahao2333/PlaidBox) | no-root-alternative | 229 | AGPL-3.0 | v2.9.2 | 7ebac3cf | 2026-12-31 |
| [Bruce-Ming/tesla-infoz-usb-lvm-root](https://github.com/Bruce-Ming/tesla-infoz-usb-lvm-root) | LVM-PV | 196 | MIT | v1.0.0 | 06c3183f | 2026-12-31 |
| [rapRabbit/esp32-lvm-gadget](https://github.com/rapRabbit/esp32-lvm-gadget) | LVM-PV | 73 | NO-LICENSE | - | 4ab7ead8 | 2026-12-30 |
| [981773252/tesla-usb-root-mark-panel](https://github.com/981773252/tesla-usb-root-mark-panel) | udev-REMOVE_CMD | 48 | NOASSERTION | v1.0.15 | f55b2a17 | 2027-01-01 |
| [AfeiFun/TslaRoot](https://github.com/AfeiFun/TslaRoot) | udev-REMOVE_CMD | 41 | MIT | - | 94236fbe | 2026-12-28 |
| [AfeiFun/MCU2-CarPlay](https://github.com/AfeiFun/MCU2-CarPlay) | root-dependent | 41 | GPL-3.0 | - | bd496a1d | 2026-12-31 |
| [Kaiser-DMr/esp32-lvm-gadget-static-analysis](https://github.com/Kaiser-DMr/esp32-lvm-gadget-static-analysis) | LVM-PV | 38 | NOASSERTION | - | 56348050 | 2026-12-30 |
| [Kaiser-DMr/Tesla-CMD](https://github.com/Kaiser-DMr/Tesla-CMD) | udev-REMOVE_CMD | 12 | NO-LICENSE | - | f145a7f2 | 2026-12-17 |
| [zhygyy/MCU2-CarPlay](https://github.com/zhygyy/MCU2-CarPlay) | root-dependent | 10 | GPL-3.0 | - | aeba6fbd | 2026-12-26 |
| [jnuyens/freedomev](https://github.com/jnuyens/freedomev) | mcu1-historical | 202 | GPL-3.0 | - | - | 2019-12-01 |
| [cn0xroot/Tesla_OS_On_QEMU](https://github.com/cn0xroot/Tesla_OS_On_QEMU) | firmware-research | 184 | GPL-3.0 | - | - | 2026-11-16 |
| [DooperJ/MCU2-CarPlay](https://github.com/DooperJ/MCU2-CarPlay) | root-dependent | 141 | GPL-3.0 | - | - | 2026-12-30 |
| [yizhixiaoheigou/DashPlay](https://github.com/yizhixiaoheigou/DashPlay) | no-root-alternative | 123 | GPL-3.0 | - | - | 2026-11-13 |
| [derrickyau9/tsla-infotainment-lab](https://github.com/derrickyau9/tsla-infotainment-lab) | firmware-research | 70 | MIT | - | - | 2026-12-19 |
| [UnmetDecade/AllPlay](https://github.com/UnmetDecade/AllPlay) | upstream-dependency | 51 | GPL-3.0 | - | - | 2026-11-15 |
| [AnalyticETH/tesla-security-research](https://github.com/AnalyticETH/tesla-security-research) | cve-research | 17 | MIT | - | - | 2026-05-31 |
| [LukeNL/tesla-mcu1-u-boot](https://github.com/LukeNL/tesla-mcu1-u-boot) | mcu1-historical | 11 | NOASSERTION | - | - | 2026-02-12 |
| [AfeiFun/MCU2-Hongguo](https://github.com/AfeiFun/MCU2-Hongguo) | root-dependent | 8 | GPL-3.0 | - | - | 2026-12-28 |
| [Jagganaut/tesla](https://github.com/Jagganaut/tesla) | mcu1-historical | 0 | GPL-3.0 | - | - | 2020-05-15 |

## 关键词发现的新项目（按星标 Top 25）

| 仓库 | 路线 | 星标 | 首次发现 | 描述 |
|---|---|---:|---|---|
| [981773252/tesla-usb-autoinstall](https://github.com/981773252/tesla-usb-autoinstall) | firmware-specific | 149 | 2026-12-31 | Tesla 离线安装盘制作工具（PlaidBox 改装车机 · 一键自动安装）：旧固件 2026.26.200.11 N-2 扇区方式 + 新固件 2026.26.300.12 LVM 触发方式，Windows/macOS 双击启动、全程离 |
| [zzctines/tesla-infoz-fsd-control](https://github.com/zzctines/tesla-infoz-fsd-control) | firmware-specific | 50 | 2026-12-30 | Tesla INFOZ 2026.26.200.11 - open FSD control authority (libQtCarGUI patch) |
| [bruce-ming/tesla-infoz-usb-lvm-root](https://github.com/bruce-ming/tesla-infoz-usb-lvm-root) | firmware-specific | 27 | 2026-12-30 | Tesla INFOZ (2026.26.300.12) USB LVM root research + offline PlaidBox installer tooling |
| [zzctines/tesla-infoz-drive-modes-tlssc](https://github.com/zzctines/tesla-infoz-drive-modes-tlssc) | firmware-patch | 26 | 2026-12-30 | Tesla INFOZ - acceleration modes / traction slider / TLSSC / auto shift / AP speed limit / USS ten-zone (GUI+VAPI patch) |
| [zzctines/tesla-infoz-smart-summon-utils](https://github.com/zzctines/tesla-infoz-smart-summon-utils) | firmware-patch | 25 | 2026-12-30 | Tesla INFOZ - smart summon 1000m leash + config-change no auto-restart (GUI/Utils patch) |
| [zzctines/lane-smooth-tesla](https://github.com/zzctines/lane-smooth-tesla) | firmware-specific | 23 | 2026-12-30 | Lane smooth visual patch (libApVizGodot + ap_visualization.zip) for Tesla INFOZ 2026.26.200.11 |
| [zzctines/tesla-infoz-no-elon-odin](https://github.com/zzctines/tesla-infoz-no-elon-odin) | firmware-patch | 20 | 2026-12-30 | Tesla INFOZ - disable 17 background services (stub) and weaken odin remote execution surface |
| [kumamotox/tesla-wifi-hotspot-plaidbox](https://github.com/kumamotox/tesla-wifi-hotspot-plaidbox) | firmware-patch | 19 | 2026-12-30 | Tesla INFOZ PlaidBox L4 app: in-car WiFi hotspot with custom SSID/WPA2 password and built-in 4G sharing |
| [emo666/tesla-30012-oneclick-root](https://github.com/emo666/tesla-30012-oneclick-root) | firmware-specific | 14 | 2027-01-01 | Tesla 2026.26.300.12 一键 Root：LilyGO T-2CAN / Waveshare ESP32-S3-RS485-CAN 固件 + U 盘镜像，插上自动 root + EAP + 召唤 1000m + PlaidB |
| [zzctines/tesla-infoz-theater-video](https://github.com/zzctines/tesla-infoz-theater-video) | firmware-patch | 13 | 2026-12-30 | Tesla INFOZ - theater app / all-gear video / in-gear fullscreen / Boombox (libQtCarGUI patch) |
| [zzctines/tesla-infoz-ota-hide](https://github.com/zzctines/tesla-infoz-ota-hide) | firmware-patch | 11 | 2026-12-30 | Tesla INFOZ - block OTA install and hide update popups/icons (libQtCarGUI patch) |
| [zzctines/tesla-infoz-vent-intro](https://github.com/zzctines/tesla-infoz-vent-intro) | firmware-patch | 11 | 2026-12-30 | Tesla INFOZ - passenger vent shutoff and welcome intro (libQtCarGUI patch) |
| [zzctines/tesla-infoz-webcam-unlock](https://github.com/zzctines/tesla-infoz-webcam-unlock) | firmware-specific | 9 | 2026-12-30 | Tesla Model 3 Intel MCU (INFOZ 2026.26.200.11) remote camera unlock: libQtCarGUI/libQtCarVAPI/QtCarServer byte patches |
| [zeenwee/tesla-root-300](https://github.com/zeenwee/tesla-root-300) | LVM-PV | 7 | 2026-12-31 | ESP32-S3 USB LVM gadget for Tesla 2026.26.300.x (INFOZ): auto root -> SSH reverse tunnel -> PlaidBox; Wi-Fi scan/connect |
| [aa8673045-lang/tesla-infoz-30012-revive](https://github.com/aa8673045-lang/tesla-infoz-30012-revive) | firmware-specific | 7 | 2027-01-01 | Tesla INFOZ 2026.26.300.12 车机 root 复活工具：重启后一键恢复 EAP / otahide / 300.12 功能补丁 / AllPlay 无线 CarPlay（Tailscale SSH） |
| [pjaxcn/allplay-tesla](https://github.com/pjaxcn/allplay-tesla) | firmware-specific | 5 | 2027-01-01 | Stable AllPlay Tesla build for CN 2026.26.200.11 |

## 固件版本态势

| 分类 | 版本 |
|---|---|
| 已验证存在 udev REMOVE_CMD 路径 | 2026.26.200.11, 2026.26.6.5 |
| 已移除 udev REMOVE_CMD 钩子 | 2026.26.300.12 |
| 上游确认修复 udev 路径 | 2026.38.5.13 |
| LVM PV 路径有实机报告 | 2026.26.300.12 |
| 固件源最新抓取到的版本（2027-01-01） | 2026.44.25.7, 2026.44.25.8, 2026.44.25.9, 2026.44.26, 2026.44.3.1, 2026.44.3.2, 2026.45.100, 2026.45.100.1, 2026.45.25.2, 2026.45.3.1, 2026.46.25.4, 2026.46.3.2 |

> 关键点：`2026.38.5.13` 仅修复了 udev `REMOVE_CMD` 路径；LVM 恶意 PV 元数据 → LBA0 加载器 → LBA131072 代理是独立技术路线，需分别跟踪。

> LVM 路线约束：B_66030（B 布局 / cmd->filter 偏移 0x66030 / 32 个 udev 环境变量 / lvm2 2.03.31 / 内核 5.4 无 DISKSEQ）；证据：单次、自述、截断的真车 marker 证据（uid=0(root)）；agent 版端到端成功无随包证据。

## 风险与合规提示

- 仅用于自有或明确授权车辆、驻车环境；Root 可能影响保修与车辆功能。
- 严格区分「研究监控」与「实机操作」；本报告只采集公开仓库元数据与 README，不执行任何利用代码。
- 关注两类供应链风险：公开示例 SSH 私钥被复用、以及仓库新增卡密/联网激活或改为非 OSI 许可。

---
生成于 2027-01-01T07:23:55 · Tesla 车机 Root 开源生态监控
