"""生成 CSDN 封面图（1200×675，代码风深色底）。

用法：
  python make-cover.py --out cover.png \
      --title "用 AI 改老项目|总被「顺手重构」？" \
      --sub "6 条提示词，把返工率压下来" \
      --chips "先读代码,划死范围,让AI自查,不许造轮子,常驻规则,交变更总结" \
      --tag "PROMPT ENGINEERING" --footer "墨衍 MoGrow  ·  CSDN"
"""
import argparse
import os

from PIL import Image, ImageDraw, ImageFont

ORANGE = (252, 85, 49)
CYAN = (56, 189, 248)
GREY = (148, 163, 184)
WHITE = (241, 245, 249)


def font(path, size, fallback="msyh.ttc"):
    for p in (path, rf"C:\Windows\Fonts\{fallback}", rf"C:\Windows\Fonts\msyh.ttc"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", required=True, help="用 | 分行，最多两行")
    ap.add_argument("--sub", default="")
    ap.add_argument("--chips", default="")
    ap.add_argument("--tag", default="")
    ap.add_argument("--footer", default="")
    ap.add_argument("--size", default="1200x675")
    a = ap.parse_args()

    W, H = (int(x) for x in a.size.lower().split("x"))
    img = Image.new("RGB", (W, H), (11, 18, 32))
    d = ImageDraw.Draw(img)

    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(11 + 13 * t), int(18 + 14 * t), int(32 + 26 * t)))
    for x in range(0, W, 40):
        d.line([(x, 0), (x, H)], fill=(255, 255, 255, 6))
    for y in range(0, H, 40):
        d.line([(0, y), (W, y)], fill=(255, 255, 255, 6))

    scale = W / 1200
    f_tag = font(r"C:\Windows\Fonts\msyh.ttc", int(20 * scale))
    f_title = font(r"C:\Windows\Fonts\msyhbd.ttc", int(62 * scale))
    f_sub = font(r"C:\Windows\Fonts\msyhbd.ttc", int(34 * scale))
    f_chip = font(r"C:\Windows\Fonts\msyh.ttc", int(24 * scale))
    f_num = font(r"C:\Windows\Fonts\msyhbd.ttc", int(22 * scale))
    f_foot = font(r"C:\Windows\Fonts\msyh.ttc", int(20 * scale))

    if a.tag:
        tw = d.textlength(a.tag, font=f_tag)
        d.rounded_rectangle([int(72 * scale), int(60 * scale), int(72 * scale) + tw + 36, int(104 * scale)], radius=8, fill=ORANGE)
        d.text((int(90 * scale), int(68 * scale)), a.tag, font=f_tag, fill=(255, 255, 255))

    ty = int(150 * scale)
    for i, line in enumerate(a.title.split("|")[:2]):
        d.text((int(72 * scale), ty), line, font=f_title, fill=WHITE if i == 0 else ORANGE)
        ty += int(78 * scale)

    if a.sub:
        d.text((int(74 * scale), ty + int(16 * scale)), a.sub, font=f_sub, fill=(203, 213, 225))

    chips = [c.strip() for c in a.chips.split(",") if c.strip()][:6]
    cy = ty + int(86 * scale)
    cw, ch, gap = int(366 * scale), int(68 * scale), int(18 * scale)
    for i, txt in enumerate(chips):
        col, row = i % 3, i // 3
        x = int(72 * scale) + col * (cw + gap)
        y = cy + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=12, fill=(17, 28, 48), outline=(45, 62, 92))
        d.rounded_rectangle([x, y, x + 6, y + ch], radius=3, fill=ORANGE if i % 2 == 0 else CYAN)
        d.text((x + int(20 * scale), y + int(12 * scale)), f"{i + 1:02d}", font=f_num, fill=CYAN if i % 2 else ORANGE)
        d.text((x + int(58 * scale), y + int(18 * scale)), txt, font=f_chip, fill=WHITE)

    if a.footer:
        d.text((int(72 * scale), H - int(65 * scale)), a.footer, font=f_foot, fill=GREY)

    img.save(a.out, "PNG")
    print(os.path.abspath(a.out), os.path.getsize(a.out))


if __name__ == "__main__":
    main()
