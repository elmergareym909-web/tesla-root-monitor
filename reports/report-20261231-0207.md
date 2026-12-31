# Tesla 车机 Root 开源生态 · 增量监控报告

- 生成时间：2026-12-31T02:07:56+00:00
- 监控仓库：22 个；累计发现：11 个
- GitHub API 请求：65 次；GitHub 通道缓存补全：0 次；剩余配额：4956
- 事件统计：P0 0 · P1 9 · P2 0

## P1 · 重要变化

| 类型 | 对象 | 标题 | 详情 |
|---|---|---|---|
| repo_push | SZK01010101010101/tesla-rootssh | [仓库有新推送: SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | pushed_at: 2026-12-30T23:17:22Z → 2026-12-31T01:42:53Z |
| new_release | SZK01010101010101/tesla-rootssh | [新版本发布: SZK01010101010101/tesla-rootssh v1.1.7](https://github.com/SZK01010101010101/tesla-rootssh/releases/tag/v1.1.7) | - 合并 PR #25（birdmichael）：补丁副本迁到 `/home/tesla/car-menu`（`/var/car-menu` 会被清理轮次删掉）+ 副本 SHA 指纹校验（OTA 后旧副本失效不误挂）+ SR 重跑清理旧副本 + 一键恢复改为「全部改完统一重启一次」（`all_skipped` / `warnings` 汇总） - 合并 PR #22（fsd-cn 完整适配）：SR 方案 A + 阶段 1/2 + 剩余  |
| new_commit | SZK01010101010101/tesla-rootssh | [新提交: SZK01010101010101/tesla-rootssh@c926305b](https://github.com/SZK01010101010101/tesla-rootssh/commit/c926305be350b9564f14c54be9259211e61ff05d) | 300.12: 适配 Atom(Intel MCU2) 车机的 LVM 触发盘（pe 调参 + CRC 重算） |
| repo_push | Bruce-Ming/tesla-infoz-usb-lvm-root | [仓库有新推送: Bruce-Ming/tesla-infoz-usb-lvm-root](https://github.com/Bruce-Ming/tesla-infoz-usb-lvm-root) | pushed_at: 2026-12-30T19:29:19Z → 2026-12-31T01:43:41Z |
| new_release | Bruce-Ming/tesla-infoz-usb-lvm-root | [新版本发布: Bruce-Ming/tesla-infoz-usb-lvm-root v1.0.0](https://github.com/Bruce-Ming/tesla-infoz-usb-lvm-root/releases/tag/v1.0.0) | # Tesla INFOZ USB LVM Root + PlaidBox 预构建镜像  对应提交 `c5f7acd`（`main` 分支）。  ## 下载镜像  \| 文件 \| 平台 \| 状态 \| 说明 \| \|---\|---\|---\|---\| \| `plaidbox_install.img.gz` \| AMD Ryzen INFOZ (2026.26.300.12) \| ✅ 实车已验证 \| 提权 + 离线安装 |
| new_commit | Bruce-Ming/tesla-infoz-usb-lvm-root | [新提交: Bruce-Ming/tesla-infoz-usb-lvm-root@0df91f00](https://github.com/Bruce-Ming/tesla-infoz-usb-lvm-root/commit/0df91f00fc3dc7b4a53ccdc50afdb7162e1f97ca) | docs(en): document v1.0.0 release assets, prebuilt images and Atom profile |
| repo_push | XiaoMiku01/allplay-tesla | [仓库有新推送: XiaoMiku01/allplay-tesla](https://github.com/XiaoMiku01/allplay-tesla) | pushed_at: 2026-12-30T02:20:51Z → 2026-12-31T02:03:01Z |
| new_commit | XiaoMiku01/allplay-tesla | [新提交: XiaoMiku01/allplay-tesla@37a2c252](https://github.com/XiaoMiku01/allplay-tesla/commit/37a2c252d840e28352871c3efb234a0bc4ae3c9b) | 增加 2026.26.300.12 构建配置 |
| firmware_mention | XiaoMiku01/allplay-tesla | [README 出现固件版本: XiaoMiku01/allplay-tesla](https://github.com/XiaoMiku01/allplay-tesla) | 新增版本: 2026.26.300.12 |

## 核心仓库快照

| 仓库 | 路线 | 星标 | 许可 | 最新版本 | 最新提交 | 最近推送 |
|---|---|---:|---|---|---|---|
| [Kaiser-DMr/Tesla-USB-Root](https://github.com/Kaiser-DMr/Tesla-USB-Root) | udev-REMOVE_CMD | 421 | NOASSERTION | v1.0.5 | c1b4c1b4 | 2026-12-30 |
| [SZK01010101010101/tesla-rootssh](https://github.com/SZK01010101010101/tesla-rootssh) | udev-REMOVE_CMD | 352 | NO-LICENSE | v1.1.7 | c926305b | 2026-12-31 |
| [XiaoMiku01/allplay-tesla](https://github.com/XiaoMiku01/allplay-tesla) | root-dependent | 251 | MIT | - | 37a2c252 | 2026-12-31 |
| [jiahao2333/PlaidBox](https://github.com/jiahao2333/PlaidBox) | no-root-alternative | 170 | AGPL-3.0 | v2.9.2 | ebf95aad | 2026-12-29 |
| [rapRabbit/esp32-lvm-gadget](https://github.com/rapRabbit/esp32-lvm-gadget) | LVM-PV | 70 | NO-LICENSE | - | 4ab7ead8 | 2026-12-30 |
| [Bruce-Ming/tesla-infoz-usb-lvm-root](https://github.com/Bruce-Ming/tesla-infoz-usb-lvm-root) | LVM-PV | 63 | MIT | v1.0.0 | 0df91f00 | 2026-12-31 |
| [AfeiFun/TslaRoot](https://github.com/AfeiFun/TslaRoot) | udev-REMOVE_CMD | 36 | MIT | - | 94236fbe | 2026-12-28 |
| [Kaiser-DMr/esp32-lvm-gadget-static-analysis](https://github.com/Kaiser-DMr/esp32-lvm-gadget-static-analysis) | LVM-PV | 33 | NOASSERTION | - | 56348050 | 2026-12-30 |
| [981773252/tesla-usb-root-mark-panel](https://github.com/981773252/tesla-usb-root-mark-panel) | udev-REMOVE_CMD | 26 | NOASSERTION | v1.0.9 | 1b1912fb | 2026-12-30 |
| [AfeiFun/MCU2-CarPlay](https://github.com/AfeiFun/MCU2-CarPlay) | root-dependent | 21 | GPL-3.0 | - | 3f905340 | 2026-12-28 |
| [Kaiser-DMr/Tesla-CMD](https://github.com/Kaiser-DMr/Tesla-CMD) | udev-REMOVE_CMD | 12 | NO-LICENSE | - | f145a7f2 | 2026-12-17 |
| [zhygyy/MCU2-CarPlay](https://github.com/zhygyy/MCU2-CarPlay) | root-dependent | 10 | GPL-3.0 | - | aeba6fbd | 2026-12-26 |
| [jnuyens/freedomev](https://github.com/jnuyens/freedomev) | mcu1-historical | 202 | GPL-3.0 | - | - | 2019-12-01 |
| [cn0xroot/Tesla_OS_On_QEMU](https://github.com/cn0xroot/Tesla_OS_On_QEMU) | firmware-research | 182 | GPL-3.0 | - | - | 2026-11-16 |
| [yizhixiaoheigou/DashPlay](https://github.com/yizhixiaoheigou/DashPlay) | no-root-alternative | 123 | GPL-3.0 | - | - | 2026-11-13 |
| [DooperJ/MCU2-CarPlay](https://github.com/DooperJ/MCU2-CarPlay) | root-dependent | 113 | GPL-3.0 | - | - | 2026-12-30 |
| [derrickyau9/tsla-infotainment-lab](https://github.com/derrickyau9/tsla-infotainment-lab) | firmware-research | 64 | MIT | - | - | 2026-12-19 |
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
| [kumamotox/tesla-wifi-hotspot-plaidbox](https://github.com/kumamotox/tesla-wifi-hotspot-plaidbox) | firmware-patch | 15 | 2026-12-30 | Tesla INFOZ PlaidBox L4 app: in-car WiFi hotspot with custom SSID/WPA2 password and built-in 4G sharing |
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
生成于 2026-12-31T02:07:56 · Tesla 车机 Root 开源生态监控
