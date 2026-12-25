#!/usr/bin/env python3
"""海报交付前自检：占位符残留、本地图片/logo 路径存在性、输出 PNG 尺寸检查。"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys
import urllib.parse


def check_html(html_path: pathlib.Path):
    text = html_path.read_text(encoding="utf-8")
    issues = []

    placeholders = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", text)))
    if placeholders:
        issues.append(f"存在未替换占位符：{', '.join(placeholders)}")

    srcs = re.findall(r'<img[^>]+src="([^"]+)"', text, re.I)
    for src in srcs:
        if src.startswith("file://"):
            p = pathlib.Path(urllib.parse.unquote(src[7:]))
            if not p.exists():
                issues.append(f"本地图片不存在：{p}")
        elif not src.startswith(("http://", "https://", "data:")):
            p = (html_path.parent / src).resolve()
            if not p.exists():
                issues.append(f"相对路径图片不存在：{p}")

    if "xyb_logo.png" not in text and "images/xyb.png" not in text:
        issues.append("未检测到小胰宝标准 logo（xyb_logo.png 或 images/xyb.png）")

    return issues, len(srcs)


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
    ap = argparse.ArgumentParser(description="检查海报 HTML 与成图 PNG")
    ap.add_argument("html", help="海报 HTML 路径")
    ap.add_argument("png", nargs="?", help="可选：成图 PNG 路径")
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

    if issues:
        print("✗ 检查未通过：")
        for it in issues:
            print(f"  - {it}")
        return 1

    print("✓ 基础检查通过（请继续用读图工具目视复核文字截断、孤字与遮挡）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
