# 海纳思（HiNAS）机顶盒刷机教程归档

> 📦 **备份说明**：海纳思系统官网（[ecoo.top](https://ecoo.top)）已停止维护，本仓库对官网「机顶盒刷机教程」分类下的 **全部 9 篇教程** 以及 **固件下载页 `/download`** 做了完整归档备份（正文 Markdown + 全部配图 + 原始页面快照），并把已失效的「网友捐赠下载节点服务器」固件链接改指向本仓库的 Release 固件备份，防止教程与固件失传。

- 来源站点：<https://ecoo.top/docs/category/机顶盒刷机教程> 、 <https://ecoo.top/download>
- 归档日期：2027-01-01
- 归档内容：9 篇教程 + 1 个下载页、108 张配图（含原站 base64 内嵌图已解码为独立文件）、13 个固件包（存于 Release，约 5.15 GB）
- 抓取工具：[`scripts/archive.py`](scripts/archive.py)（可重复运行校验/更新）

---

## 📚 教程目录

| # | 教程 | 适用设备 / 芯片 | 归档文件 | 原文链接 |
|---|------|----------------|---------|---------|
| 1 | TTL 刷机（海思） | 海思 hi3798mv100/200/300（需 USB-TTL 小板） | [docs/ttl-flash.md](docs/ttl-flash.md) | [原文](https://ecoo.top/docs/tutorial-basics/ttl-flash) |
| 2 | USB 刷机（海思） | 海思 hi3798mv100/200/300（U 盘 + 短接） | [docs/usb-flash.md](docs/usb-flash.md) | [原文](https://ecoo.top/docs/tutorial-basics/usb-flash) |
| 3 | ADB 刷机（海思） | 海思 hi3798mv100/200/300（免拆机，需已破解安卓） | [docs/adb-flash.md](docs/adb-flash.md) | [原文](https://ecoo.top/docs/tutorial-basics/adb-flash) |
| 4 | 玩客云（晶晨 S805）刷机 | 晶晨 S805：玩客云 / 赚3 / ws1608 / onecloud | [docs/s805.md](docs/s805.md) | [原文](https://ecoo.top/docs/tutorial-basics/s805) |
| 5 | 瑞芯微（RK3399-SW799）刷机 | 瑞芯微 RK3399：SW799 核心板（4G+16G+NVMe+双千兆） | [docs/rk3399sw799.md](docs/rk3399sw799.md) | [原文](https://ecoo.top/docs/tutorial-basics/rk3399sw799) |
| 6 | 瑞芯微（RK3229 / 和逸云）刷机 | 瑞芯微 RK3229：移动和逸云家庭云存储盒子 | [docs/rk3229.md](docs/rk3229.md) | [原文](https://ecoo.top/docs/tutorial-basics/rk3229) |
| 7 | 恩兔 TTL 刷机（海思芯片） | 海思 hi3798mv200：恩兔 N2（reg: hi3798mv2dmc） | [docs/n2-ttl-flash.md](docs/n2-ttl-flash.md) | [原文](https://ecoo.top/docs/tutorial-basics/n2-ttl-flash) |
| 8 | 瑞芯微（RK3566-OEC / OEC-T）刷机 | 瑞芯微 RK3566：OEC / OEC-Turbo（ec0520） | [docs/rk3566.md](docs/rk3566.md) | [原文](https://ecoo.top/docs/tutorial-basics/rk3566) |
| 9 | 比特米盒（晶晨 S905X）刷机 | 晶晨 S905X：私家云二代 / 比特米盒 / cumebox2 / cm2-b | [docs/cumebox2.md](docs/cumebox2.md) | [原文](https://ecoo.top/docs/tutorial-basics/cumebox2) |
| 10 | 系统固件下载页 | 各芯片固件下载（页面已归档，链接已指向 Release 备份） | [docs/download.md](docs/download.md) | [原文](https://ecoo.top/download) |

---

## 📥 固件下载页与固件备份（202604 版）

- 归档页面：[docs/download.md](docs/download.md)（原始快照：[site-snapshot/download.html](site-snapshot/download.html)）
- 原「网友捐赠下载节点服务器」（`node4.histb.com:9088` / `node2.histb.com` / `node.histb.com:9088`）的 3 条线路、每条 13 个文件链接**均已失效**，归档页里 39 处链接已统一改为指向本仓库 Release 的备份附件。
- 固件备份 Release：[**hinas-202604 — 海纳思系统 202604 版本固件合集**](https://github.com/billypala/hinas-tutorials-archive/releases/tag/hinas-202604)（13 个 zip，约 5.15 GB，全部通过 zip 完整性校验；每个文件的 SHA-256 见 Release 说明）
- 版本说明：原官网网盘分流最新只到 **202602** 版，本备份为网友从捐赠节点备份出的**最后最新版 202604**。

| # | 文件 | 适用 | 大小 |
|---|------|------|------|
| 1 | `TTL-hi3798mv100-32bit.zip` | hi3798mv100 TTL 串口刷机包（含全部 100 机型，armv7） | 534.6 MB |
| 2 | `TTL-hi3798mv200-64bit.zip` | hi3798mv200 TTL 串口刷机包（含全部 200 机型，arm64） | 578.6 MB |
| 3 | `TTL-hi3798mv200-n2ns1-64bit.zip` | hi3798mv200 恩兔 N2 特别版 TTL 串口刷机包（arm64） | 572.3 MB |
| 4 | `TTL-hi3798mv300-64bit.zip` | hi3798mv300 TTL 串口刷机包（含全部 300 机型，arm64） | 575.1 MB |
| 5 | `mv100-mdmo1a-usb-flash.zip` | hi3798mv100 USB 刷机包（mdmo1a，armv7） | 281.5 MB |
| 6 | `mv100-mdmo1b-usb-flash.zip` | hi3798mv100 USB 刷机包（mdmo1b，armv7） | 281.5 MB |
| 7 | `mv100-mdmo1c-usb-flash.zip` | hi3798mv100 USB 刷机包（mdmo1c，armv7） | 281.5 MB |
| 8 | `mv100-mdmo1d-usb-flash.zip` | hi3798mv100 USB 刷机包（mdmo1d，armv7） | 281.5 MB |
| 9 | `mv100-mdmo1f-usb-flash.zip` | hi3798mv100 USB 刷机包（mdmo1f，armv7） | 281.5 MB |
| 10 | `mv100-mdmo1g-usb-flash.zip` | hi3798mv100 USB 刷机包（mdmo1g，armv7） | 281.5 MB |
| 11 | `mv200-mv2dmb-usb-flash-64.zip` | hi3798mv200 USB 刷机包（mv2dmb，arm64） | 304.2 MB |
| 12 | `mv300-mv3dmw-usb-flash-64.zip` | hi3798mv300 USB 刷机包（mv3dmw，arm64） | 305.8 MB |
| 13 | `Ubuntu_hinas_s805_armhf_5.15.79.img.zip` | 玩客云 S805 晶晨 USB 刷机包（确保已刷底包，armv7） | 709.5 MB |

> 固件体积较大（单个 280 MB ~ 710 MB，GitHub 仓库单文件限制 100 MB），因此**不放进 git 仓库**，统一存放于 GitHub Release 附件，页面链接形如：`https://github.com/billypala/hinas-tutorials-archive/releases/download/hinas-202604/<文件名>`。

---

## 🗂 目录结构

```
.
├── README.md              # 本文件：归档说明与教程/固件索引
├── docs/                  # 10 篇 Markdown 正文（9 篇教程 + 1 篇下载页，图片为本地相对路径）
├── assets/images/         # 归档的全部配图（108 张，含 inline-* 为原站 base64 内嵌图）
├── site-snapshot/         # 原始页面 HTML 快照（category.html + 9 篇教程 + download.html）
└── scripts/archive.py     # 归档抓取脚本（BeautifulSoup + markdownify）
```

## 🔧 技术说明

- 正文由官网 Docusaurus 页面（v3.9.2）服务端渲染 HTML 经 `markdownify` 转换而来，保留标题层级、表格、代码块、提示块（警告/注意/提示 → 引用块）。
- 原站 13 张以 `data:image/...;base64` 内嵌的图片已解码为独立文件（`assets/images/inline-<slug>-<n>.<ext>`），其余 95 张原图直接下载。
- 下载页 `docs/download.md` 中原本 3 条线路共 39 处 `histb.com` 文件链接已由脚本统一改为 Release 附件地址（`releases/download/hinas-202604/<文件名>`）；归档页已按原作者页面去重，仅保留一份 13 行的表格并更名为「最新分流备份 版本 202604」（原 3 条线路完整内容见原始快照 `site-snapshot/download.html`）；`alist.ecoo.top` 网盘分流地址保持原样并备注「里面最新版本为 202602」，是否可用请自行确认。
- 9 篇教程正文中原本指向原站 `https://ecoo.top/download` 的链接（`ttl-flash.md`、`n2-ttl-flash.md` 各 1 处「作者发布的官方网站下载地址」）已由脚本改为指向归档后的下载页 [`docs/download.md`](docs/download.md)。
- 9 篇教程正文里指向原站（`ecoo.top`）及旧固件下载站（`node4.histb.com` 等）的链接保留为绝对地址未改动；**旧节点链接可能已失效**，固件请改用上方 Release 备份（同名的 `mv100/mv200/mv300/TTL` 文件均已备份；`rk3229/rk3399sw799/rk3566/cumebox2/s805` 等教程中的专属工具/固件外链不在 202604 合集内，未镜像）。
- 重新抓取：`pip install beautifulsoup4 markdownify` 后运行 `python scripts/archive.py`。

## ⚖️ 版权与免责声明

- 本仓库收录的教程文字、图片及固件版权均归 **原作者（海纳思系统 / ecoo.top）** 所有，本仓库仅作**非营利的存档备份**用途，未对内容主张任何额外权利，也不附带任何开源许可证。
- 教程内容（含刷机步骤、固件地址、工具链接）为原站历史信息，未经二次验证，刷机有风险（变砖/失去保修），操作风险自负。
- 若原作者认为本备份不妥，请提 Issue 联系，将立即删除相关内容。
