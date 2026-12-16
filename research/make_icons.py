# -*- coding: utf-8 -*-
"""从红盾原图生成网站图标资源（iOS 桌面图标 / favicon / manifest / 首页内联图）。

输入：research/assets/shield-logo-alt.png（1254×1254 已确认无水印原图）
输出：
  research/assets/shield-logo.png        1024×1024 主图（备份进 main）
  research/assets/shield-logo-web.webp    384px  首页红盾展示（base64 内联）
  research/assets/shield-crest.webp        96px  左上角品牌小标（base64 内联）
  <deploy>/apple-touch-icon.png           180×180
  <deploy>/icon-192.png                   192×192
  <deploy>/icon-512.png                   512×512
  <deploy>/favicon.png                     64×64
  <deploy>/manifest.webmanifest

图标一律铺满整块（不预切圆角）：iOS 会自己用 squircle 裁切，
预切会在四角留下透明/黑边。
"""
import io
import json
import os

from PIL import Image

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "research", "assets", "shield-logo-alt.png")
ASSETS = os.path.join(BASE, "research", "assets")
DEPLOY = os.path.join(BASE, ".deploy-gh-pages")

# 原图里盾牌约占画面 50% 宽、66% 高，四周留白偏多；裁到中心 1000px 让盾牌在
# 桌面图标里更饱满（≈63% 宽），又不至于切到盾牌边缘的高光。
CROP_BOX = (127, 127, 1127, 1127)


def save_png(im, path, size):
    im.resize((size, size), Image.LANCZOS).convert("RGB").save(
        path, "PNG", optimize=True)
    print("  %-28s %d×%d  %6.1f KB" % (
        os.path.relpath(path, BASE), size, size, os.path.getsize(path) / 1024))


def main():
    im = Image.open(SRC).convert("RGB")
    print("source:", im.size)
    master = im.crop(CROP_BOX)

    os.makedirs(os.path.join(ASSETS), exist_ok=True)
    os.makedirs(DEPLOY, exist_ok=True)

    save_png(master, os.path.join(ASSETS, "shield-logo.png"), 1024)
    save_png(master, os.path.join(DEPLOY, "apple-touch-icon.png"), 180)
    save_png(master, os.path.join(DEPLOY, "icon-192.png"), 192)
    save_png(master, os.path.join(DEPLOY, "icon-512.png"), 512)
    save_png(master, os.path.join(DEPLOY, "favicon.png"), 64)

    # 首页展示用：方形原图（圆形裁切交给 CSS 的 border-radius:50% 做抗锯齿），
    # 不用预先羽化 —— 羽化会把盾牌左右边缘一起淡掉。
    emblem = master.resize((512, 512), Image.LANCZOS).convert("RGB")
    for name, size, q in (("shield-emblem.webp", 512, 86),
                          ("shield-crest.webp", 128, 90)):
        out = os.path.join(ASSETS, name)
        emblem.resize((size, size), Image.LANCZOS).save(
            out, "WEBP", quality=q, method=6)
        print("  %-28s %d×%d  %6.1f KB" % (
            os.path.relpath(out, BASE), size, size, os.path.getsize(out) / 1024))

    manifest = {
        "name": "网安战略情报",
        "short_name": "网安战略情报",
        "description": "AI 与网络安全领域的投融资图谱、行业动态与战略研判。",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "orientation": "portrait",
        "background_color": "#090608",
        "theme_color": "#090608",
        "lang": "zh-CN",
        "icons": [
            {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"},
        ],
    }
    path = os.path.join(DEPLOY, "manifest.webmanifest")
    with io.open(path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("  %-28s          %6.1f KB" % (
        os.path.relpath(path, BASE), os.path.getsize(path) / 1024))


if __name__ == "__main__":
    main()
