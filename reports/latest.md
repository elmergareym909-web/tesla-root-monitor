# Tesla 车机 Root 开源生态 · 增量监控报告

- 生成时间：2027-01-01T09:57:32+00:00
- 监控仓库：22 个；累计发现：16 个
- GitHub API 请求：64 次；GitHub 通道缓存补全：0 次；剩余配额：4960
- 事件统计：P0 0 · P1 5 · P2 0

## P1 · 重要变化

| 类型 | 对象 | 标题 | 详情 |
|---|---|---|---|
| repo_push | Kaiser-DMr/Tesla-USB-Root | [仓库有新推送: Kaiser-DMr/Tesla-USB-Root](https://github.com/Kaiser-DMr/Tesla-USB-Root) | pushed_at: 2026-12-30T04:00:28Z → 2027-01-01T09:38:05Z |
| new_commit | Kaiser-DMr/Tesla-USB-Root | [新提交: Kaiser-DMr/Tesla-USB-Root@ad963d52](https://github.com/Kaiser-DMr/Tesla-USB-Root/commit/ad963d5273d4790aa664a678c97dff0211412754) | fix: align Surge Tesla module with CN API config |
| repo_push | SZK01010101010101/tesla-rootssh | [仓库有新推送: SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | pushed_at: 2027-01-01T06:16:05Z → 2027-01-01T09:23:52Z |
| new_release | SZK01010101010101/tesla-rootssh | [新版本发布: SZK01010101010101/tesla-rootssh v1.1.13](https://github.com/SZK01010101010101/tesla-rootssh/releases/tag/v1.1.13) | **修复（升级必看）** - **「已是 root 仍 Operation not permitted」写盘失败**：根因是 App 自己把日志 / `fixip.sh` / `job.txt` / `remote/` / `*.out` 写进了 `Contents/Resources/scripts/` → 代码签名封条被写坏（`codesign --verify --deep --strict` 报 `a sealed resour |
| new_commit | SZK01010101010101/tesla-rootssh | [新提交: SZK01010101010101/tesla-rootssh@bbdcdaf0](https://github.com/SZK01010101010101/tesla-rootssh/commit/bbdcdaf04902dc8eb89a0b5597b3e7ef9d372849) | v1.1.13：运行期文件移出 App 包（修「已是 root 仍 Operation not permitted」）+ 移除豆包控车页 |

## 核心仓库快照

| 仓库 | 路线 | 星标 | 许可 | 最新版本 | 最新提交 | 最近推送 |
|---|---|---:|---|---|---|---|
| [SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | udev-REMOVE_CMD | 679 | NO-LICENSE | v1.1.13 | bbdcdaf0 | 2027-01-01 |
| [Kaiser-DMr/Tesla-USB-Root](https://github.com/Kaiser-DMr/Tesla-USB-Root) | udev-REMOVE_CMD | 515 | NOASSERTION | v1.0.5 | ad963d52 | 2027-01-01 |
| [XiaoMiku01/allplay-tesla](https://github.com/XiaoMiku01/allplay-tesla) | root-dependent | 298 | MIT | - | 37a2c252 | 2026-12-31 |
| [jiahao2333/PlaidBox](https://github.com/jiahao2333/PlaidBox) | no-root-alternative | 235 | AGPL-3.0 | v2.9.2 | 7ebac3cf | 2026-12-31 |
| [Bruce-Ming/tesla-infoz-usb-lvm-root](https://github.com/Bruce-Ming/tesla-infoz-usb-lvm-root) | LVM-PV | 200 | MIT | v1.0.0 | 06c3183f | 2026-12-31 |
| [rapRabbit/esp32-lvm-gadget](https://github.com/rapRabbit/esp32-lvm-gadget) | LVM-PV | 73 | NO-LICENSE | - | 4ab7ead8 | 2026-12-30 |
| [981773252/tesla-usb-root-mark-panel](https://github.com/981773252/tesla-usb-root-mark-panel) | udev-REMOVE_CMD | 54 | NOASSERTION | v1.0.17 | b12e92f2 | 2027-01-01 |
| [AfeiFun/MCU2-CarPlay](https://github.com/AfeiFun/MCU2-CarPlay) | root-dependent | 43 | GPL-3.0 | - | bd496a1d | 2026-12-31 |
| [AfeiFun/TslaRoot](https://github.com/AfeiFun/TslaRoot) | udev-REMOVE_CMD | 42 | MIT | - | 94236fbe | 2026-12-28 |
| [Kaiser-DMr/esp32-lvm-gadget-static-analysis](https://github.com/Kaiser-DMr/esp32-lvm-gadget-static-analysis) | LVM-PV | 38 | NOASSERTION | - | 56348050 | 2026-12-30 |
| [Kaiser-DMr/Tesla-CMD](https://github.com/Kaiser-DMr/Tesla-CMD) | udev-REMOVE_CMD | 12 | NO-LICENSE | - | f145a7f2 | 2026-12-17 |
| [zhygyy/MCU2-CarPlay](https://github.com/zhygyy/MCU2-CarPlay) | root-dependent | 10 | GPL-3.0 | - | aeba6fbd | 2026-12-26 |
| [jnuyens/freedomev](https://github.com/jnuyens/freedomev) | mcu1-historical | 202 | GPL-3.0 | - | - | 2019-12-01 |
| [cn0xroot/Tesla_OS_On_QEMU](https://github.com/cn0xroot/Tesla_OS_On_QEMU) | firmware-research | 184 | GPL-3.0 | - | - | 2026-11-16 |
| [DooperJ/MCU2-CarPlay](https://github.com/DooperJ/MCU2-CarPlay) | root-dependent | 144 | GPL-3.0 | - | - | 2026-12-30 |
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
| [981773252/tesla-usb-autoinstall](https://github.com/981773252/tesla-usb-autoinstall) | firmware-specific | 174 | 2026-12-31 | Tesla 离线安装盘制作工具（PlaidBox 改装车机 · 一键自动安装）：旧固件 2026.26.200.11 N-2 扇区方式 + 新固件 2026.26.300.12 LVM 触发方式，Windows/macOS 双击启动、全程离 |
| [zzctines/tesla-infoz-fsd-control](https://github.com/zzctines/tesla-infoz-fsd-control) | firmware-specific | 50 | 2026-12-30 | Tesla INFOZ 2026.26.200.11 - open FSD control authority (libQtCarGUI patch) |
| [zzctines/tesla-infoz-drive-modes-tlssc](https://github.com/zzctines/tesla-infoz-drive-modes-tlssc) | firmware-patch | 29 | 2026-12-30 | Tesla INFOZ - acceleration modes / traction slider / TLSSC / auto shift / AP speed limit / USS ten-zone (GUI+VAPI patch) |
| [bruce-ming/tesla-infoz-usb-lvm-root](https://github.com/bruce-ming/tesla-infoz-usb-lvm-root) | firmware-specific | 27 | 2026-12-30 | Tesla INFOZ (2026.26.300.12) USB LVM root research + offline PlaidBox installer tooling |
| [zzctines/tesla-infoz-smart-summon-utils](https://github.com/zzctines/tesla-infoz-smart-summon-utils) | firmware-patch | 25 | 2026-12-30 | Tesla INFOZ - smart summon 1000m leash + config-change no auto-restart (GUI/Utils patch) |
| [zzctines/lane-smooth-tesla](https://github.com/zzctines/lane-smooth-tesla) | firmware-specific | 23 | 2026-12-30 | Lane smooth visual patch (libApVizGodot + ap_visualization.zip) for Tesla INFOZ 2026.26.200.11 |
| [emo666/tesla-30012-oneclick-root](https://github.com/emo666/tesla-30012-oneclick-root) | firmware-specific | 23 | 2027-01-01 | Tesla 2026.26.300.12 一键 Root：LilyGO T-2CAN / Waveshare ESP32-S3-RS485-CAN 固件 + U 盘镜像，插上自动 root + EAP + 召唤 1000m + PlaidB |
| [zzctines/tesla-infoz-no-elon-odin](https://github.com/zzctines/tesla-infoz-no-elon-odin) | firmware-patch | 20 | 2026-12-30 | Tesla INFOZ - disable 17 background services (stub) and weaken odin remote execution surface |
| [kumamotox/tesla-wifi-hotspot-plaidbox](https://github.com/kumamotox/tesla-wifi-hotspot-plaidbox) | firmware-patch | 19 | 2026-12-30 | Tesla INFOZ PlaidBox L4 app: in-car WiFi hotspot with custom SSID/WPA2 password and built-in 4G sharing |
| [zzctines/tesla-infoz-theater-video](https://github.com/zzctines/tesla-infoz-theater-video) | firmware-patch | 13 | 2026-12-30 | Tesla INFOZ - theater app / all-gear video / in-gear fullscreen / Boombox (libQtCarGUI patch) |
| [zzctines/tesla-infoz-ota-hide](https://github.com/zzctines/tesla-infoz-ota-hide) | firmware-patch | 11 | 2026-12-30 | Tesla INFOZ - block OTA install and hide update popups/icons (libQtCarGUI patch) |
| [zzctines/tesla-infoz-vent-intro](https://github.com/zzctines/tesla-infoz-vent-intro) | firmware-patch | 11 | 2026-12-30 | Tesla INFOZ - passenger vent shutoff and welcome intro (libQtCarGUI patch) |
| [zzctines/tesla-infoz-webcam-unlock](https://github.com/zzctines/tesla-infoz-webcam-unlock) | firmware-specific | 9 | 2026-12-30 | Tesla Model 3 Intel MCU (INFOZ 2026.26.200.11) remote camera unlock: libQtCarGUI/libQtCarVAPI/QtCarServer byte patches |
| [aa8673045-lang/tesla-infoz-30012-revive](https://github.com/aa8673045-lang/tesla-infoz-30012-revive) | firmware-specific | 8 | 2027-01-01 | Tesla INFOZ 2026.26.300.12 车机 root 复活工具：重启后一键恢复 EAP / otahide / 300.12 功能补丁 / AllPlay 无线 CarPlay（Tailscale SSH） |
| [zeenwee/tesla-root-300](https://github.com/zeenwee/tesla-root-300) | LVM-PV | 7 | 2026-12-31 | ESP32-S3 USB LVM gadget for Tesla 2026.26.300.x (INFOZ): auto root -> SSH reverse tunnel -> PlaidBox; Wi-Fi scan/connect |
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
生成于 2027-01-01T09:57:32 · Tesla 车机 Root 开源生态监控
