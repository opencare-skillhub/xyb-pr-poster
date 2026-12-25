#!/usr/bin/env python3
"""将海报 HTML 渲染为 2K PNG（默认 765×1360 @2x = 1530×2720），可选导出微信轻量 JPG。"""
import argparse
import pathlib
import shutil
import subprocess
import sys

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]


def find_chrome() -> str:
    for p in CHROME_CANDIDATES:
        if pathlib.Path(p).exists():
            return p
    for name in ("google-chrome", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return found
    sys.exit("未找到 Chrome/Chromium，请先安装浏览器。")


def main() -> int:
    ap = argparse.ArgumentParser(description="渲染 xyb-pr-poster HTML 为高清 PNG / 轻量 JPG")
    ap.add_argument("html", help="输入 HTML 文件路径")
    ap.add_argument("out_png", help="输出 PNG 文件路径")
    ap.add_argument("--width", type=int, default=765, help="逻辑宽（默认 765）")
    ap.add_argument("--height", type=int, default=1360, help="逻辑高（默认 1360）")
    ap.add_argument("--scale", type=int, default=2, help="设备像素比（默认 2 → 1530×2720）")
    ap.add_argument("--jpg", default=None, help="可选：另存微信转发用 1080px 宽轻量 JPG 路径")
    ap.add_argument("--jpg-width", type=int, default=1080, help="JPG 目标宽度（默认 1080）")
    ap.add_argument("--jpg-quality", type=int, default=85, help="JPG 压缩质量（默认 85）")
    args = ap.parse_args()

    html_path = pathlib.Path(args.html).expanduser().resolve()
    out_png = pathlib.Path(args.out_png).expanduser().resolve()
    if not html_path.exists():
        sys.exit(f"输入 HTML 不存在：{html_path}")
    out_png.parent.mkdir(parents=True, exist_ok=True)

    chrome = find_chrome()
    cmd = [
        chrome,
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        f"--force-device-scale-factor={args.scale}",
        f"--window-size={args.width},{args.height}",
        f"--screenshot={out_png}",
        f"file://{html_path}",
    ]
    res = subprocess.run(cmd, stderr=subprocess.DEVNULL)
    if res.returncode != 0 or not out_png.exists():
        sys.exit(f"渲染失败：exit={res.returncode}")

    print(f"PNG: {out_png} ({out_png.stat().st_size // 1024} KB)")

    if args.jpg:
        out_jpg = pathlib.Path(args.jpg).expanduser().resolve()
        out_jpg.parent.mkdir(parents=True, exist_ok=True)
        if not shutil.which("sips"):
            print("⚠️ 未检测到 macOS sips，跳过 JPG 导出。")
        else:
            subprocess.run(
                [
                    "sips",
                    "--resampleWidth", str(args.jpg_width),
                    "-s", "format", "jpeg",
                    "-s", "formatOptions", str(args.jpg_quality),
                    str(out_png),
                    "--out", str(out_jpg),
                ],
                stdout=subprocess.DEVNULL,
                check=True,
            )
            print(f"JPG: {out_jpg} ({out_jpg.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
