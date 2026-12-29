#!/usr/bin/env python3
"""海报交付前自检：占位符残留、图片/logo 路径、HTTPS 链接、campaign.json 强调词校验与实渲溢出检测。"""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys
import urllib.parse

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]


def find_chrome():
    for p in CHROME_CANDIDATES:
        if pathlib.Path(p).exists():
            return p
    for name in ("google-chrome", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return found
    return None


def check_https_url(url: str, label: str):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.username or parsed.password:
        return f"{label} 须为无凭据 HTTPS 链接：{url}"
    return None


def check_html(html_path: pathlib.Path):
    text = html_path.read_text(encoding="utf-8")
    issues = []

    placeholders = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", text)))
    if placeholders:
        issues.append(f"存在未替换占位符：{', '.join(placeholders)}")

    srcs = re.findall(r'<img[^>]+src="([^"]+)"', text, re.I)
    for src in srcs:
        if src.startswith("{{"):
            continue
        if src.startswith("file://"):
            p = pathlib.Path(urllib.parse.unquote(src[7:]))
            if not p.exists():
                issues.append(f"本地图片不存在：{p}")
        elif not src.startswith(("http://", "https://", "data:")):
            p = (html_path.parent / src).resolve()
            if not p.exists():
                issues.append(f"相对路径图片不存在：{p}")

    hrefs = re.findall(r'<a[^>]+href="([^"]+)"', text, re.I)
    for href in hrefs:
        if href.startswith("{{") or href.startswith("#"):
            continue
        err = check_https_url(href, "<a> 链接")
        if err:
            issues.append(err)

    if "xyb_logo.png" not in text and "images/xyb.png" not in text:
        issues.append("未检测到小胰宝标准 logo（xyb_logo.png 或 images/xyb.png）")

    return issues, len(srcs)


def check_campaign_json(json_path: pathlib.Path):
    """借鉴 GCC-xyb-poster：校验非空字段、HTTPS 二维码链接与标题强调词匹配。"""
    issues = []
    data = json.loads(json_path.read_text(encoding="utf-8"))

    qr = data.get("qr") or {}
    qr_url = qr.get("url", "")
    if not isinstance(qr_url, str) or not qr_url.strip():
        issues.append("campaign.json 缺少 qr.url")
    else:
        err = check_https_url(qr_url, "qr.url")
        if err:
            issues.append(err)

    qr_lines = qr.get("lines") or []
    if len(qr_lines) != 2 or any(not str(x).strip() for x in qr_lines):
        issues.append("campaign.json 的 qr.lines 应包含两行非空说明")

    tasks = data.get("tasks") or []
    if not tasks:
        issues.append("campaign.json 缺少 tasks 列表")
    for idx, t in enumerate(tasks, 1):
        lead = str(t.get("lead", "")).strip()
        key = str(t.get("key", "")).strip()
        if not lead:
            issues.append(f"任务 {idx:02d} 缺少 lead 标题")
        if key and key not in lead:
            issues.append(f"任务 {idx:02d} 强调词「{key}」未原样出现在标题「{lead}」中")
        for req in ("question", "act", "out", "fit"):
            if not str(t.get(req, "")).strip():
                issues.append(f"任务 {idx:02d} 缺少字段：{req}")

    return issues, len(tasks)


def check_overflow(html_path: pathlib.Path, width: int, height: int):
    """实渲 DOM 检测横向文字溢出（scrollWidth > clientWidth + 2）。"""
    chrome = find_chrome()
    if not chrome:
        return ["未找到 Chrome/Chromium，跳过 --check-overflow"]
    js_probe = (
        "const bad=[];"
        "for (const el of document.querySelectorAll('div,p,span,b,strong,a,h1,h2,h3')) {"
        "  if (!el.innerText || !el.innerText.trim()) continue;"
        "  const cs=getComputedStyle(el);"
        "  if (cs.display==='none' || cs.visibility==='hidden') continue;"
        "  if (el.clientWidth>0 && el.scrollWidth>el.clientWidth+2) {"
        "    bad.push(el.className + ':' + el.innerText.trim().slice(0,18) + ' (' + el.scrollWidth + '>' + el.clientWidth + ')');"
        "  }"
        "}"
        "if (bad.length) { const pre=document.createElement('pre'); pre.id='__overflow__'; pre.textContent=JSON.stringify(bad); document.body.appendChild(pre); }"
    )
    raw = html_path.read_text(encoding="utf-8")
    probe_html = raw.replace("</body>", f"<script>{js_probe}</script></body>")
    tmp = html_path.parent / ".overflow_probe.tmp.html"
    try:
        tmp.write_text(probe_html, encoding="utf-8")
        out = subprocess.check_output(
            [
                chrome,
                "--headless",
                "--disable-gpu",
                "--no-sandbox",
                f"--window-size={width},{height}",
                "--dump-dom",
                f"file://{tmp}",
            ],
            stderr=subprocess.DEVNULL,
            text=True,
        )
        m = re.search(r'<pre id="__overflow__">(.*?)</pre>', out, re.S)
        if m:
            import html as _html
            hits = json.loads(_html.unescape(m.group(1)))
            return [f"文字横向溢出：{h}" for h in hits[:12]]
    finally:
        tmp.unlink(missing_ok=True)
    return []


def check_png(png_path: pathlib.Path):
    if not png_path.exists():
        return [f"输出 PNG 不存在：{png_path}"], None
    dims = None
    if shutil.which("sips"):
        out = subprocess.check_output(
            ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(png_path)],
            text=True,
        )
        w = re.search(r"pixelWidth:\s*(\d+)", out)
        h = re.search(r"pixelHeight:\s*(\d+)", out)
        if w and h:
            dims = (int(w.group(1)), int(h.group(1)))
    return [], dims


def main() -> int:
    ap = argparse.ArgumentParser(description="检查海报 HTML、成图 PNG 与可选 campaign.json / 溢出")
    ap.add_argument("html", help="海报 HTML 路径")
    ap.add_argument("png", nargs="?", help="可选：成图 PNG 路径")
    ap.add_argument("--campaign", default=None, help="可选：校验 campaign.json（HTTPS/强调词/必填字段）")
    ap.add_argument("--check-overflow", action="store_true", help="用 headless Chrome 检测横向文字溢出")
    ap.add_argument("--width", type=int, default=765, help="溢出检测视口宽（默认 765）")
    ap.add_argument("--height", type=int, default=1360, help="溢出检测视口高（默认 1360）")
    args = ap.parse_args()

    hp = pathlib.Path(args.html).expanduser().resolve()
    if not hp.exists():
        sys.exit(f"HTML 不存在：{hp}")

    issues, n_imgs = check_html(hp)
    print(f"HTML：{hp}（引用图片 {n_imgs} 张）")

    if args.png:
        pp = pathlib.Path(args.png).expanduser().resolve()
        p_issues, dims = check_png(pp)
        issues.extend(p_issues)
        if dims:
            print(f"PNG：{pp}（{dims[0]}×{dims[1]}，{pp.stat().st_size // 1024} KB）")

    if args.campaign:
        cp = pathlib.Path(args.campaign).expanduser().resolve()
        if not cp.exists():
            sys.exit(f"campaign.json 不存在：{cp}")
        c_issues, n_tasks = check_campaign_json(cp)
        issues.extend(c_issues)
        print(f"Campaign：{cp}（任务 {n_tasks} 项）")

    if args.check_overflow:
        o_issues = check_overflow(hp, args.width, args.height)
        issues.extend(o_issues)
        print(f"溢出检测：{args.width}×{args.height}（命中 {len(o_issues)} 处）")

    if issues:
        print("✗ 检查未通过：")
        for it in issues:
            print(f"  - {it}")
        return 1

    print("✓ 基础检查通过（请继续用读图工具目视复核文字截断、孤字与遮挡）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
