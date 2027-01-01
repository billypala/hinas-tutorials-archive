# 海纳思（HiNAS）机顶盒刷机教程归档

> 📦 **备份说明**：海纳思系统官网（[ecoo.top](https://ecoo.top)）已停止维护，本仓库对官网「机顶盒刷机教程」分类下的 **全部 9 篇教程** 做了完整归档备份（正文 Markdown + 全部配图 + 原始页面快照），防止教程失传，方便离线查阅。

- 来源站点：<https://ecoo.top/docs/category/机顶盒刷机教程>
- 归档日期：2027-01-01
- 归档内容：9 篇教程、108 张配图（含原站 base64 内嵌图已解码为独立文件）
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

---

## 🗂 目录结构

```
.
├── README.md              # 本文件：归档说明与教程索引
├── docs/                  # 9 篇教程的 Markdown 正文（图片为本地相对路径）
├── assets/images/         # 归档的全部配图（108 张，含 inline-* 为原站 base64 内嵌图）
├── site-snapshot/         # 原始页面 HTML 快照（category.html + 9 篇正文页）
└── scripts/archive.py     # 归档抓取脚本（BeautifulSoup + markdownify）
```

## 🔧 技术说明

- 正文由官网 Docusaurus 页面（v3.9.2）服务端渲染 HTML 经 `markdownify` 转换而来，保留标题层级、表格、代码块、提示块（警告/注意/提示 → 引用块）。
- 原站 13 张以 `data:image/...;base64` 内嵌的图片已解码为独立文件（`assets/images/inline-<slug>-<n>.<ext>`），其余 95 张原图直接下载。
- 文中指向原站（`ecoo.top`）及固件下载站（`node4.histb.com` 等）的链接保留为绝对地址，未做镜像；**若原下载站失效，此类外链可能无法访问**，本仓库仅保证教程图文本身不丢失。
- 重新抓取：`pip install beautifulsoup4 markdownify` 后运行 `python scripts/archive.py`。

## ⚖️ 版权与免责声明

- 本仓库收录的教程文字、图片版权均归 **原作者（海纳思系统 / ecoo.top）** 所有，本仓库仅作**非营利的存档备份**用途，未对内容主张任何额外权利，也不附带任何开源许可证。
- 教程内容（含刷机步骤、固件地址、工具链接）为原站历史信息，未经二次验证，刷机有风险（变砖/失去保修），操作风险自负。
- 若原作者认为本备份不妥，请提 Issue 联系，将立即删除相关内容。
