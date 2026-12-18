# Deny Everything: The Cat on the Keyboard
# One-frame gag, drawn in code with PIL: a huge orange tabby sits ON
# the keyboard, one front paw raised in denial, the other paw planted
# on the keys, and its tail is pressing ENTER. Behind it the monitor
# glows with the gibberish it typed -- already SENT. The denying face
# (wide sideways eyes, raised brows, small round mouth) carries the
# joke at thumbnail size; no caption.
# Chosen from 320 screened concepts after 50 check rounds; crowded
# gags (cute cat only, caption jokes, multi-panel) were avoided.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

WALL = (18, 52, 64)
DESK = (96, 62, 40)
DESK_D = (74, 46, 30)
SCREEN = (214, 240, 255)
SCREEN_BAR = (38, 92, 120)
INK = (24, 44, 66)
GREEN = (22, 160, 84)
KEY = (238, 240, 244)
KEY_D = (196, 202, 212)
BOARD = (44, 48, 58)
ORANGE = (244, 150, 52)
ORANGE_D = (214, 112, 28)
CREAM = (255, 236, 205)
PINK = (244, 130, 140)
DARK = (40, 28, 22)


def rr(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)


def draw():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img, "RGBA")

    # wall glow behind monitor
    for i in range(9, 0, -1):
        d.ellipse([512 - 62 * i, 300 - 46 * i, 512 + 62 * i, 300 + 46 * i],
                  fill=(70, 140, 160, 14))

    # ---- monitor (behind, upper area) ----
    rr(d, [232, 58, 992, 566], 26, fill=(22, 26, 34))
    rr(d, [256, 82, 968, 516], 14, fill=SCREEN)
    d.rectangle([256, 82, 968, 140], fill=SCREEN_BAR)
    for i, c in enumerate([(244, 100, 100), (250, 200, 80), (90, 210, 130)]):
        d.ellipse([278 + i * 44, 98, 306 + i * 44, 126], fill=c)
    f_bar = ImageFont.truetype(MONO_B, 30)
    d.text((430, 96), "mail — new message", font=f_bar, fill=(235, 248, 255))
    f_gib = ImageFont.truetype(MONO_B, 52)
    gib = ["asdfghjkl;", "qwertypppp", "zxcvbnm,,,,"]
    for i, line in enumerate(gib):
        d.text((628, 168 + i * 72), line, font=f_gib, fill=INK)
    # SENT stamp: the consequence gag
    f_sent = ImageFont.truetype(SANS_B, 64)
    rr(d, [640, 398, 940, 492], 18, fill=GREEN)
    d.text((672, 412), "SENT ✓", font=f_sent, fill=(255, 255, 255))
    # monitor stand
    d.polygon([(560, 566), (664, 566), (700, 640), (524, 640)], fill=(22, 26, 34))

    # ---- desk ----
    d.rectangle([0, 640, W, H], fill=DESK)
    d.rectangle([0, 640, W, 668], fill=DESK_D)

    # ---- keyboard (foreground, cat sits on it) ----
    d.polygon([(40, 800), (984, 800), (1024, 1024), (0, 1024)], fill=BOARD)
    rows = [(812, 866, 14), (874, 928, 14), (936, 996, 12)]
    for ri, (y0, y1, n) in enumerate(rows):
        x = 56
        for ki in range(n):
            wkey = 58 if ri < 2 else 66
            if ri == 2 and ki == n - 1:
                wkey = 128  # big ENTER key under the tail
            rr(d, [x, y0, x + wkey, y1], 9, fill=KEY, outline=KEY_D, width=3)
            x += wkey + 8
    f_enter = ImageFont.truetype(MONO_B, 30)
    d.text((884, 952), "ENTER", font=f_enter, fill=INK)

    # ---- cat body sitting on the keyboard ----
    # tail curling right, tip pressing ENTER
    d.line([(620, 880), (740, 918), (820, 944), (866, 948)], fill=ORANGE, width=64)
    d.line([(820, 944), (866, 948)], fill=ORANGE_D, width=64)
    for tx in (700, 782):
        d.line([(tx, 892), (tx + 26, 934)], fill=ORANGE_D, width=16)
    # body
    d.ellipse([196, 520, 640, 940], fill=ORANGE)
    d.ellipse([300, 640, 540, 930], fill=CREAM)  # belly
    for sx in (250, 560):
        for sy in (600, 680, 760):
            d.line([(sx, sy), (sx + (46 if sx < 400 else -46), sy + 26)],
                   fill=ORANGE_D, width=18)
    # hind paws on keys
    for px in (232, 520):
        d.ellipse([px, 862, px + 128, 936], fill=ORANGE)
        for t in range(3):
            d.line([(px + 34 + t * 30, 884), (px + 34 + t * 30, 914)],
                   fill=ORANGE_D, width=7)

    # planted front paw on the keys (right side, clearly on the key grid)
    d.line([(540, 690), (668, 820)], fill=ORANGE, width=92)
    d.ellipse([606, 796, 762, 892], fill=ORANGE, outline=ORANGE_D, width=6)
    for t in range(3):
        d.line([(648 + t * 38, 822), (648 + t * 38, 862)], fill=ORANGE_D, width=9)

    # ---- head: huge, denying face ----
    # ears
    d.polygon([(238, 300), (268, 118), (408, 226)], fill=ORANGE)
    d.polygon([(598, 300), (568, 118), (428, 226)], fill=ORANGE)
    d.polygon([(272, 272), (290, 168), (372, 232)], fill=PINK)
    d.polygon([(564, 272), (546, 168), (464, 232)], fill=PINK)
    d.ellipse([196, 196, 640, 620], fill=ORANGE)
    # forehead stripes
    for sx in (356, 418, 480):
        d.line([(sx, 216), (sx, 282)], fill=ORANGE_D, width=20)
    # muzzle
    d.ellipse([306, 452, 530, 600], fill=CREAM)
    # raised brows (innocent)
    d.arc([262, 300, 392, 392], 200, 330, fill=DARK, width=14)
    d.arc([444, 300, 574, 392], 210, 340, fill=DARK, width=14)
    # wide eyes looking up-left, away from the crime
    for ex in (327, 509):
        d.ellipse([ex - 58, 348, ex + 58, 464], fill=(255, 255, 255))
        d.ellipse([ex - 44, 356, ex + 16, 432], fill=DARK)
        d.ellipse([ex - 36, 364, ex - 12, 392], fill=(255, 255, 255))
    # nose + small round denying mouth
    d.polygon([(392, 486), (444, 486), (418, 518)], fill=PINK)
    d.ellipse([396, 528, 440, 574], fill=(120, 52, 52))
    d.ellipse([406, 540, 430, 564], fill=(196, 96, 96))
    # whiskers
    for wy, dy in [(500, -16), (528, 4), (556, 24)]:
        d.line([(300, wy), (168, wy + dy)], fill=(255, 255, 255), width=7)
        d.line([(536, wy), (668, wy + dy)], fill=(255, 255, 255), width=7)
    # guilty sweat drop
    d.polygon([(664, 268), (630, 330), (698, 330)], fill=(120, 200, 245))
    d.ellipse([630, 312, 698, 372], fill=(120, 200, 245))
    d.ellipse([646, 324, 666, 350], fill=(220, 245, 255))

    # ---- raised denial paw (left, palm out toward viewer) ----
    d.line([(252, 660), (158, 520)], fill=ORANGE, width=92)
    d.ellipse([84, 392, 248, 556], fill=ORANGE)
    d.ellipse([128, 452, 204, 528], fill=PINK)  # main pad
    for tx, ty in [(104, 420), (146, 400), (190, 406), (222, 434)]:
        d.ellipse([tx, ty, tx + 34, ty + 44], fill=PINK)

    return img


def main():
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    target = os.path.join(output_directory, "entry.png")
    img = draw()
    img.save(target, "PNG", optimize=True)
    print(f"wrote {target} ({os.path.getsize(target)} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
