#!/usr/bin/env python3
"""Front page for Sunday 29 November 2026, drawn with PIL.

Seven stories on one page. The lead is Taiwan: the opposition KMT wins
the local elections and voters back bringing nuclear power back, 62% to
38%. Below it: the school blast in Kunar, Afghanistan; Spain's snap
election; two more tankers hit by mines near Hormuz; funerals for the two
MSF staff killed in Gaza; a record drone night over Ukraine and Russia;
and the Myanmar airstrike on a wedding. All pictures are PIL shapes,
no photos.
"""
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
EDGE = PAGE - MARGIN
PAPER = (247, 243, 233)
INK = (20, 20, 20)
ACCENT = (165, 30, 30)
NAVY = (26, 60, 110)
MUTED = (105, 100, 90)
GOLD = (232, 178, 44)

FONTS = {
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "serif_r": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}


def T(kind, size):
    return ImageFont.truetype(FONTS[kind], size)


def fit_lines(drw, text, fnt, width):
    """Split text into lines that fit width, keeping manual breaks."""
    out = []
    for chunk in text.split("\n"):
        current = ""
        for word in chunk.split():
            trial = f"{current} {word}".strip()
            if drw.textlength(trial, font=fnt) <= width or not current:
                current = trial
            else:
                out.append(current)
                current = word
        if current:
            out.append(current)
    return out


def text_block(drw, x, y, text, fnt, width, lead=4, fill=INK):
    for line in fit_lines(drw, text, fnt, width):
        drw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + lead
    return y


def rule(drw, y, x0=MARGIN, x1=EDGE, weight=2):
    drw.line([(x0, y), (x1, y)], fill=INK, width=weight)


canvas = Image.new("RGB", (PAGE, PAGE), PAPER)
drw = ImageDraw.Draw(canvas)

drw.rectangle([10, 10, PAGE - 11, PAGE - 11], outline=INK, width=3)
drw.rectangle([18, 18, PAGE - 19, PAGE - 19], outline=INK, width=1)

# ---- masthead ----
title = "THE WORLD TODAY"
tf = T("serif", 62)
drw.text(((PAGE - drw.textlength(title, font=tf)) / 2, 34), title,
         font=tf, fill=INK)
rule(drw, 118, MARGIN, EDGE, 3)
rule(drw, 124, MARGIN, EDGE, 1)
dateline = "SUNDAY  •  29 NOVEMBER 2026  •  ONE DAY, ONE PAGE"
df = T("sans_b", 18)
drw.text(((PAGE - drw.textlength(dateline, font=df)) / 2, 136), dateline,
         font=df, fill=INK)
rule(drw, 168, MARGIN, EDGE, 1)

# ---- lead story ----
y = 182
kick = T("sans_b", 16)
drw.text((MARGIN, y), "TAIWAN — ELECTIONS", font=kick, fill=ACCENT)
y += 26
y = text_block(drw, MARGIN, y,
               "Taiwan votes for a comeback: opposition sweeps the locals, nuclear power returns",
               T("serif", 40), EDGE - MARGIN, lead=2)
y += 6
y = text_block(
    drw, MARGIN, y,
    "The opposition Kuomintang takes 11 of 22 mayor and county posts to the "
    "ruling DPP's 10, and voters back reviving nuclear power — 7.43 million "
    "yes to 4.56 million no, 62% — ending the island's nuclear-free era.",
    T("sans", 16), EDGE - MARGIN, lead=3, fill=(52, 50, 46))
y += 12
# wide art band: dawn sky, ballot box, ballot going in, rising sun
ax0, ay0, ax1, ay1 = MARGIN, y, EDGE, y + 118
drw.rectangle([ax0, ay0, ax1, ay1], fill=(30, 52, 96))
drw.ellipse([ax1 - 150, ay0 + 14, ax1 - 86, ay0 + 78], fill=(232, 178, 44))
drw.polygon([(ax0, ay1), (ax0 + 240, ay0 + 88), (ax0 + 460, ay1)],
            fill=(22, 40, 78))
drw.polygon([(ax0 + 360, ay1), (ax0 + 580, ay0 + 70), (ax0 + 800, ay1)],
            fill=(18, 34, 68))
# ballot box, left of centre
bx, by = ax0 + 120, ay1
drw.rectangle([bx, by - 62, bx + 170, by], fill=(222, 208, 182))
drw.rectangle([bx, by - 62, bx + 170, by - 46], fill=ACCENT)
drw.rectangle([bx + 66, by - 52, bx + 104, by - 44], fill=(20, 20, 20))
# ballot paper sliding into the slot, with a check mark
drw.rectangle([bx + 66, by - 104, bx + 104, by - 50], fill=(250, 248, 242))
drw.line([(bx + 74, by - 80), (bx + 80, by - 72), (bx + 96, by - 94)],
         fill=ACCENT, width=4)
# ballot box front stays plain so the caption below stays readable
# queue of voters, right side: simple silhouettes
for vx in (ax0 + 560, ax0 + 640, ax0 + 720):
    drw.ellipse([vx, ay0 + 62, vx + 26, ay0 + 88], fill=(247, 243, 233))
    drw.polygon([(vx - 4, ay1), (vx + 2, ay0 + 88), (vx + 24, ay0 + 88),
                 (vx + 30, ay1)], fill=(247, 243, 233))
drw.text((ax0 + 14, ay1 - 28), "TAIPEI  —  KMT 11, DPP 10  •  NUCLEAR: 62% YES",
         font=T("sans_b", 16), fill=(250, 248, 242))
y = ay1 + 14
rule(drw, y)
y += 14

# ---- six more stories: 3 columns x 2 rows ----
CARDS = [
    ("KUNAR", "Blast beside a school kills 10, most of them pupils",
     "An explosion at a mining-explosives depot beside a school in "
     "Asadabad kills 10 and wounds about 110. Funerals are held for the dead.",
     "school"),
    ("SPAIN", "Spain votes in a snap general election",
     "38.7 million Spaniards vote today for 350 Congress seats; polls put "
     "the conservative People's Party ahead of the Socialists.",
     "vote"),
    ("HORMUZ", "Two more tankers hit mines in the Gulf",
     "Iran's navy says two tankers exploded and caught fire after striking "
     "mines near Khasab, in a week of attacks on Gulf shipping.",
     "tanker"),
    ("GAZA", "Funerals for two MSF staff killed in Gaza",
     "Mourners bury two MSF watchmen killed outside a clinic in Gaza City. "
     "Seventeen of the charity's staff have now died in Gaza.",
     "cross"),
    ("UKRAINE", "A record drone night over Russia and Ukraine",
     "Russia says it downed 1,246 Ukrainian drones overnight. Ten civilians "
     "are killed in Ukraine, seven of them in Nizhyn.",
     "drone"),
    ("MYANMAR", "Airstrike on a wedding kills about 20",
     "Witnesses say three days of airstrikes killed about 60 in Myanmar, "
     "21 of them at a wedding in Moe Bye — five of them children.",
     "flame"),
]

CW = (EDGE - MARGIN - 2 * 22) // 3
CH = 190


def pict(box, kind):
    x0, y0, x1, y1 = box
    drw.rectangle(box, outline=INK, width=1)
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2
    if kind == "vote":
        drw.rectangle([x0, y0, x1, y1], fill=(228, 234, 242))
        drw.rectangle([x0 + 58, y0 + 30, x0 + 136, y1 - 12], fill=NAVY)
        drw.rectangle([x0 + 58, y0 + 30, x0 + 136, y0 + 46], fill=ACCENT)
        drw.rectangle([x0 + 72, y0 + 56, x0 + 122, y0 + 66],
                      fill=(255, 255, 255))
        drw.line([(x0 + 140, y0 + 56), (x0 + 154, y0 + 72),
                  (x0 + 176, y0 + 40)], fill=ACCENT, width=5)
    elif kind == "school":
        drw.rectangle([x0, y0, x1, y1], fill=(44, 40, 58))
        drw.ellipse([x1 - 56, y0 + 8, x1 - 16, y0 + 48], fill=(232, 148, 64))
        drw.rectangle([x0 + 40, y1 - 34, x0 + 120, y1], fill=(222, 208, 182))
        drw.polygon([(x0 + 32, y1 - 34), (x0 + 80, y1 - 56),
                     (x0 + 128, y1 - 34)], fill=ACCENT)
        for cx2, cy2, r in [(x0 + 140, y0 + 52, 10), (x0 + 152, y0 + 40, 13),
                            (x0 + 166, y0 + 26, 10)]:
            drw.ellipse([cx2 - r, cy2 - r, cx2 + r, cy2 + r],
                        fill=(170, 162, 150))
    elif kind == "tanker":
        drw.rectangle([x0, y0, x1, y1], fill=(16, 32, 56))
        drw.rectangle([x0, y1 - 26, x1, y1 - 18], fill=(30, 60, 100))
        drw.rectangle([x0 + 30, cy - 6, x0 + 150, cy + 14], fill=(40, 40, 44))
        drw.rectangle([x0 + 118, cy - 22, x0 + 140, cy - 6], fill=(60, 60, 66))
        drw.polygon([(x0 + 60, cy - 6), (x0 + 74, cy - 34),
                     (x0 + 88, cy - 6)], fill=(232, 120, 40))
        drw.polygon([(x0 + 76, cy - 6), (x0 + 86, cy - 26),
                     (x0 + 96, cy - 6)], fill=(250, 200, 60))
    elif kind == "drone":
        drw.rectangle([x0, y0, x1, y1], fill=(16, 22, 40))
        for sx, sy in [(x0 + 22, y0 + 16), (x1 - 26, y0 + 30),
                       (x0 + 40, y1 - 20), (x1 - 16, y1 - 26)]:
            drw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
        drw.ellipse([cx - 24, cy - 9, cx + 24, cy + 9], fill=(130, 130, 130))
        for dx, dy in [(-28, -12), (28, -12), (-28, 12), (28, 12)]:
            drw.line([(cx + dx, cy + dy), (cx + dx * 0.6, cy + dy * 0.6)],
                     fill=(210, 210, 210), width=3)
            drw.ellipse([cx + dx - 8, cy + dy - 2, cx + dx + 8, cy + dy + 2],
                        outline=(255, 255, 255), width=2)
    elif kind == "cross":
        drw.rectangle([x0, y0, x1, y1], fill=(228, 216, 192))
        drw.rectangle([cx - 11, y0 + 12, cx + 11, y1 - 12],
                      fill=(255, 255, 255))
        drw.rectangle([x0 + 20, cy - 11, x1 - 20, cy + 11],
                      fill=(255, 255, 255))
        drw.rectangle([cx - 4, y0 + 20, cx + 4, y1 - 20], fill=ACCENT)
        drw.rectangle([x0 + 28, cy - 4, x1 - 28, cy + 4], fill=ACCENT)
    elif kind == "flame":
        drw.rectangle([x0, y0, x1, y1], fill=(24, 20, 28))
        drw.polygon([(cx, y0 + 10), (cx + 26, cy + 6), (cx + 12, y1 - 12),
                     (cx - 12, y1 - 12), (cx - 26, cy + 6)],
                    fill=(232, 120, 40))
        drw.polygon([(cx, cy - 2), (cx + 14, cy + 12), (cx + 6, y1 - 16),
                     (cx - 6, y1 - 16), (cx - 14, cy + 12)],
                    fill=(250, 200, 60))
        drw.ellipse([cx - 6, cy + 8, cx + 6, cy + 20], fill=(255, 240, 180))


for i, (kick, head, body, kind) in enumerate(CARDS):
    col, row = i % 3, i // 3
    x = MARGIN + col * (CW + 22)
    yy = y + row * (CH + 14)
    pict((x, yy, x + CW, yy + 78), kind)
    ty = yy + 84
    drw.text((x, ty), kick, font=T("sans_b", 14), fill=ACCENT)
    ty += 20
    ty = text_block(drw, x, ty, head, T("serif", 19), CW, lead=1)
    text_block(drw, x, ty + 3, body, T("sans", 13), CW, lead=2,
               fill=(52, 50, 46))

y = y + 2 * CH + 14 + 8
rule(drw, y)
y += 10
drw.text((MARGIN, y),
         "THE WORLD TODAY  •  Seven stories that defined Sunday, 29 November 2026.",
         font=T("sans", 14), fill=INK)
y += 22
drw.text((MARGIN, y),
         "ALSO: Two Italians killed in a Kuwait drone attack  •  LA shaken by a 5.0 quake  •  Spain into the Davis Cup final.",
         font=T("sans", 13), fill=MUTED)
rule(drw, y + 26, MARGIN, EDGE, 1)
drw.text((MARGIN, y + 34),
         "MARKETS (28 NOV CLOSE):  S&P 500  +1.6%   •   Gold $3,652   •   Brent crude $95.27   •   Bitcoin $59,300",
         font=T("sans_b", 15), fill=INK)

canvas.save("entry.png", optimize=True)
print("saved entry.png", canvas.size)
