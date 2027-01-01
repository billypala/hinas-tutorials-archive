#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
海纳思（HiNAS）机顶盒刷机教程归档脚本
1) 抓取 ecoo.top 官方文档「机顶盒刷机教程」分类下的 9 篇教程，转换为 Markdown 并本地化配图；
2) 抓取 /download 固件下载页，并把「网友捐赠下载节点服务器」中已失效的 histb.com 文件链接
   统一改指向本仓库 GitHub Release（tag: hinas-202604）的固件备份附件；
同时保留原始 HTML 快照。

用法: python scripts/archive.py
"""
import os
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".pylibs"))
sys.path.insert(0, str(ROOT.parent / ".pylibs"))

from bs4 import BeautifulSoup  # noqa: E402
from markdownify import markdownify as md  # noqa: E402

BASE = "https://ecoo.top"
CATEGORY_URL = BASE + "/docs/category/%E6%9C%BA%E9%A1%B6%E7%9B%92%E5%88%B7%E6%9C%BA%E6%95%99%E7%A8%8B"
DOWNLOAD_URL = BASE + "/download"
REPO_SLUG = "billypala/hinas-tutorials-archive"
RELEASE_TAG = "hinas-202604"
RELEASE_BASE = f"https://github.com/{REPO_SLUG}/releases/download/{RELEASE_TAG}"
RELEASE_PAGE = f"https://github.com/{REPO_SLUG}/releases/tag/{RELEASE_TAG}"
# 教程正文里指向原站 /download 的链接，统一改指向归档后的下载页
DOWNLOAD_DOC_URL = f"https://github.com/{REPO_SLUG}/blob/main/docs/download.md"

# (slug, 中文标题, 设备/芯片标签, 原文路径)
TUTORIALS = [
    ("ttl-flash", "TTL 刷机（海思）", "海思 hi3798mv100/200/300 通用", "/docs/tutorial-basics/ttl-flash"),
    ("usb-flash", "USB 刷机（海思）", "海思 hi3798mv100/200/300 通用", "/docs/tutorial-basics/usb-flash"),
    ("adb-flash", "ADB 刷机（海思）", "海思 hi3798mv100/200/300 通用", "/docs/tutorial-basics/adb-flash"),
    ("s805", "玩客云（晶晨 S805）刷机", "晶晨 S805（玩客云/赚3/ws1608/onecloud）", "/docs/tutorial-basics/s805"),
    ("rk3399sw799", "瑞芯微（RK3399-SW799）刷机", "瑞芯微 RK3399（SW799 核心板）", "/docs/tutorial-basics/rk3399sw799"),
    ("rk3229", "瑞芯微（RK3229 / 和逸云）刷机", "瑞芯微 RK3229（移动和逸云家庭云）", "/docs/tutorial-basics/rk3229"),
    ("n2-ttl-flash", "恩兔 TTL 刷机（海思芯片）", "海思 hi3798mv200（恩兔 N2）", "/docs/tutorial-basics/n2-ttl-flash"),
    ("rk3566", "瑞芯微（RK3566-OEC / OEC-T）刷机", "瑞芯微 RK3566（OEC / OEC-Turbo，ec0520）", "/docs/tutorial-basics/rk3566"),
    ("cumebox2", "比特米盒（晶晨 S905X）刷机", "晶晨 S905X（私家云二代/比特米盒/cumebox2/cm2-b）", "/docs/tutorial-basics/cumebox2"),
]

DOCS_DIR = ROOT / "docs"
IMG_DIR = ROOT / "assets" / "images"
SNAP_DIR = ROOT / "site-snapshot"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
    "Accept-Language": "zh-CN,zh;q=0.9",
}


def fetch(url, binary=False, retry=3):
    last = None
    for i in range(retry):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
                return data if binary else data.decode("utf-8", errors="replace")
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"fetch failed: {url}: {last}")


def localize_images(content: BeautifulSoup, slug: str, downloaded: set, failed: list):
    """下载正文中引用的图片到 assets/images/，并改写 img src 为本地相对路径。
    原站部分图片是 base64 data URI 内嵌，解码为独立文件保存。"""
    from bs4 import Comment

    for c in content.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()

    for n, img in enumerate(content.find_all("img"), 1):
        src = (img.get("src") or "").strip()
        if not src:
            continue
        if src.startswith("data:"):
            # data:image/png;base64,.... -> 解码落盘
            m = re.match(r"data:image/([a-zA-Z0-9.+-]+);base64,(.*)", src, re.S)
            if not m:
                continue
            ext = {"jpeg": "jpg", "svg+xml": "svg"}.get(m.group(1).lower(), m.group(1).lower())
            import base64
            try:
                data = base64.b64decode(m.group(2))
                if not data:
                    raise RuntimeError("empty inline image")
                name = f"inline-{slug}-{n}.{ext}"
                (IMG_DIR / name).write_bytes(data)
                downloaded.add(name)
                img["src"] = f"../assets/images/{name}"
            except Exception as e:  # noqa: BLE001
                failed.append((f"inline:{slug}#{n}", str(e)))
            continue
        full = src if src.startswith("http") else BASE + ("" if src.startswith("/") else "/") + src
        name = os.path.basename(urlparse(full).path.split("?")[0])
        if not name:
            continue
        local = IMG_DIR / name
        if not local.exists():
            try:
                data = fetch(full, binary=True)
                if len(data) == 0:
                    raise RuntimeError("empty file")
                IMG_DIR.mkdir(parents=True, exist_ok=True)
                local.write_bytes(data)
                downloaded.add(name)
                time.sleep(0.15)
            except Exception as e:  # noqa: BLE001
                failed.append((full, str(e)))
                continue
        img["src"] = f"../assets/images/{name}"


def preprocess(content: BeautifulSoup):
    """清理 Docusaurus 页面噪声，把提示块转成 blockquote"""
    # 1) 去掉标题旁的锚点链接（​ 零宽字符）
    for a in content.select("a.hash-link"):
        a.decompose()
    # 2) 去掉代码块拷贝按钮 / 外链图标
    for b in content.select("button, .theme-code-block .copyButton, svg"):
        if b.find_parent("div", class_=lambda c: c and "theme-admonition" in c):
            b.decompose()  # 提示块里的 svg 图标
        elif b.name == "button":
            b.decompose()
    # 3) admonition（警告/注意/提示）-> blockquote
    label_map = {
        "theme-admonition-danger": "危险",
        "theme-admonition-warning": "警告",
        "theme-admonition-caution": "注意",
        "theme-admonition-info": "信息",
        "theme-admonition-tip": "提示",
        "theme-admonition-note": "备注",
    }
    for adm in content.select("div.theme-admonition"):
        head = adm.select_one('[class*="admonitionHeading"]')
        label = ""
        if head:
            label = re.sub(r"\s+", "", head.get_text()).replace("\u200b", "").strip("：:")
            head.decompose()
        if not label:
            for k, v in label_map.items():
                if k in adm.get("class", []):
                    label = v
                    break
        label = label or "提示"
        for ic in adm.select('[class*="admonitionIcon"], svg'):
            ic.decompose()
        bq = content.new_tag("blockquote")
        p = content.new_tag("p")
        strong = content.new_tag("strong")
        strong.string = label
        p.append(strong)
        bq.append(p)
        body_wrap = adm.select_one('[class*="admonitionContent"]') or adm
        for child in list(body_wrap.contents):
            bq.append(child.extract())
        adm.replace_with(bq)
    # 3.5) 相对链接补全为绝对 URL，指向原站
    for a in content.find_all("a", href=True):
        href = a["href"]
        if href.startswith("/") and not href.startswith("//"):
            a["href"] = BASE + href
    # 4) 去掉零宽字符
    for t in content.find_all(string=lambda s: s and "\u200b" in s):
        t.replace_with(t.replace("\u200b", ""))
    return content


def to_markdown(content: BeautifulSoup) -> str:
    def lang(el):
        for c in (el.get("class") or []):
            if c.startswith("language-"):
                return c[len("language-"):]
        return ""

    text = md(
        str(content),
        heading_style="ATX",
        bullets="-",
        strip=["script", "style"],
        code_language_callback=lang,
    )
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)  # 清除原站文本里的 NUL 等控制符

    # 还原 markdownify 对链接文本里下划线的转义（代码块外）
    parts = text.split("```")
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace("\\_", "_")
    text = "```".join(parts)
    return text.strip() + "\n"


def archive_download_page():
    """归档 /download 页面：链接改指向 Release 固件备份"""
    html = fetch(DOWNLOAD_URL)
    (SNAP_DIR / "download.html").write_text(html, encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")
    content = soup.select_one("article div.theme-doc-markdown") or soup.select_one("article")
    if content is None:
        print("download page: FAIL no article")
        return

    preprocess(content)

    # 失效的 histb.com 下载节点链接 -> 本仓库 Release 备份附件
    rewritten = 0
    for a in content.find_all("a", href=True):
        if "histb.com" in a["href"]:
            asset = os.path.basename(urlparse(a["href"]).path.split("?")[0])
            a["href"] = f"{RELEASE_BASE}/{asset}"
            rewritten += 1

    # ---- 按批注精简归档页结构 ----
    # 1) 删去重复的「2 HK 线路」「3 北部线路」两个表格段落（h3 及其后全部内容）
    for h3 in list(content.find_all("h3")):
        t = h3.get_text(strip=True)
        if t.startswith("2 ") or t.startswith("3 ") or "HK" in t or "北部" in t:
            node = h3
            while node is not None:
                nxt = node.find_next_sibling()
                node.decompose()
                node = nxt
    # 2) 原「网友捐赠下载节点服务器」小节标题 -> 「最新分流备份 版本 202604」
    for h2 in content.find_all("h2"):
        if "网友捐赠下载节点服务器" in h2.get_text():
            h2.clear()
            h2.append("最新分流备份 版本 202604")
    # 3) 删去原节点说明文字与「1.移动线路 100M网速」小标题
    for p in list(content.find_all("p")):
        if "以下3个下载节点文件都一致" in p.get_text():
            p.decompose()
    for h3 in list(content.find_all("h3")):
        if "移动线路" in h3.get_text():
            h3.decompose()
    # 4) alist 阿里云盘链接下方加 202602 备注
    for h2 in content.find_all("h2"):
        if "alist" in h2.get_text().lower():
            nxt = h2.find_next_sibling()
            while nxt is not None and nxt.name != "p":
                nxt = nxt.find_next_sibling()
            if nxt is not None:
                note = soup.new_tag("blockquote")
                note.string = "备注：阿里云盘（alist）里面最新版本为 202602；更新的 202604 版见下方备份。"
                nxt.insert_after(note)
            break

    body = to_markdown(content)
    notice = (
        "## 归档说明（原页面链接已重指向备份）\n\n"
        "> 海纳思系统官网已停止维护，原「网友捐赠下载节点服务器」（`node4.histb.com` / `node2.histb.com` / `node.histb.com`）"
        "的文件链接均已失效。本页为原页面备份，下方表格中的文件下载链接**已统一改指向本仓库 Release 备份**：\n>\n"
        f"> - 固件备份合集：[{RELEASE_TAG}（202604 版，13 个文件，约 5.15 GB）]({RELEASE_PAGE})\n"
        "> - 说明：原官网网盘分流最新只到 202602 版；此备份为网友从捐赠下载节点备份出的**最后最新版 202604**，"
        "适用于海思 hi3798mv100 / mv200 / mv300（含恩兔 N2）TTL 与 USB 刷机包及玩客云 S805 包。\n"
        "> - 原页面 3 条线路（移动 / HK / 北部）表格内容相同，归档时去重仅保留一份，并更名为「最新分流备份 版本 202604」。\n\n"
    )
    # 插到一级标题之后
    m = re.search(r"^# .*$", body, flags=re.M)
    if m:
        body = body[: m.end()] + "\n\n" + notice + body[m.end():].lstrip("\n")
    else:
        body = notice + body

    front = (
        "---\n"
        "title: \"系统固件下载\"\n"
        f"source: \"{DOWNLOAD_URL}\"\n"
        f"archived: \"{time.strftime('%Y-%m-%d')}\"\n"
        "---\n\n"
    )
    (DOCS_DIR / "download.md").write_text(front + body, encoding="utf-8")
    print(f"download page OK -> docs/download.md ({len(body)} chars), rewritten histb links: {rewritten}")


def main():
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    SNAP_DIR.mkdir(parents=True, exist_ok=True)

    downloaded, failed, report = set(), [], []

    # 分类页快照
    try:
        cat_html = fetch(CATEGORY_URL)
        (SNAP_DIR / "category.html").write_text(cat_html, encoding="utf-8")
    except Exception as e:  # noqa: BLE001
        print("category snapshot failed:", e)

    for idx, (slug, title, device, path) in enumerate(TUTORIALS, 1):
        url = BASE + path
        html = fetch(url)
        (SNAP_DIR / f"{slug}.html").write_text(html, encoding="utf-8")

        soup = BeautifulSoup(html, "html.parser")
        content = soup.select_one("article div.theme-doc-markdown") or soup.select_one("article")
        if content is None:
            print(f"[{idx}/9] FAIL no article: {slug}")
            continue

        localize_images(content, slug, downloaded, failed)
        preprocess(content)
        # 教程内的原站 /download 链接 -> 归档后的下载页（docs/download.md）
        for a in content.find_all("a", href=True):
            if re.match(r"^https?://(www\.)?ecoo\.top/download/?$", a["href"]):
                a["href"] = DOWNLOAD_DOC_URL
        body = to_markdown(content)

        # 去除正文开头重复的 H1 标题（标题已放入 frontmatter 与正文标题统一保留一份）
        h1 = content.find("h1")
        page_title = h1.get_text(strip=True) if h1 else title

        front = (
            "---\n"
            f"title: \"{page_title}\"\n"
            f"source: \"{url}\"\n"
            f"archived: \"{time.strftime('%Y-%m-%d')}\"\n"
            "---\n\n"
        )
        (DOCS_DIR / f"{slug}.md").write_text(front + body, encoding="utf-8")
        report.append((idx, slug, page_title, len(body)))
        print(f"[{idx}/9] OK {slug} -> docs/{slug}.md  ({len(body)} chars)  title={page_title}")

    archive_download_page()

    print(f"\nimages downloaded: {len(downloaded)}, failed: {len(failed)}")
    for f in failed:
        print("  IMG FAIL:", f)


if __name__ == "__main__":
    main()
