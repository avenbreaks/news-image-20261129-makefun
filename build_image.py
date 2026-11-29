#!/usr/bin/env python3
"""Draw THE WORLD TODAY for Sunday, 29 November 2026.

A single-page newspaper, rendered with PIL out of rectangles, polygons
and ellipses — no photographs. The front page leads with Taiwan: the
opposition wins the local elections and the island votes nuclear power
back in. Six further stories fill a three-by-two grid below the lead:
the Kunar school blast, Spain's snap election, mines in the Gulf,
the MSF funerals in Gaza, a record drone night, and a wedding struck
in Myanmar. A footer carries the day's other news and the markets.

Run: python3 build_image.py  (writes entry.png, 1024x1024)
"""
import sys

from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
PAD = 36
RIGHT = SIDE - PAD
CREAM = (247, 243, 233)
BLACK = (22, 22, 22)
RED = (168, 32, 32)
BLUE = (28, 62, 112)
GREY = (104, 99, 88)
AMBER = (233, 179, 45)
BODYINK = (54, 51, 47)
SKY = (32, 54, 98)
NIGHT = (18, 24, 42)

FONT_FILES = {
    "headline": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "body": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "bold": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}

STORIES = [
    {
        "tag": "KUNAR",
        "title": "School blast kills 10 pupils in Afghanistan",
        "text": "A depot of mining explosives blows up beside a school "
        "in Asadabad: 10 dead, about 110 hurt, most of them children.",
        "art": "school",
    },
    {
        "tag": "SPAIN",
        "title": "Spaniards vote in a snap election",
        "text": "38.7 million voters choose 350 Congress seats today. "
        "Polls put the conservative People's Party ahead of the "
        "governing Socialists.",
        "art": "ballot",
    },
    {
        "tag": "HORMUZ",
        "title": "Mines hit two more tankers in the Gulf",
        "text": "Two tankers explode and catch fire after striking mines "
        "near Khasab, Iran's navy says — the latest attacks on Gulf "
        "shipping.",
        "art": "ship",
    },
    {
        "tag": "GAZA",
        "title": "Gaza buries two slain MSF staff",
        "text": "Mourners lay to rest two MSF watchmen killed outside a "
        "clinic in Gaza City. Seventeen of the charity's staff have "
        "now died in Gaza.",
        "art": "candle",
    },
    {
        "tag": "UKRAINE",
        "title": "Drone night breaks records on both sides",
        "text": "Russia claims 1,246 Ukrainian drones downed in one night. "
        "Ten civilians are killed in Ukraine, seven of them in the "
        "town of Nizhyn.",
        "art": "drone",
    },
    {
        "tag": "MYANMAR",
        "title": "Wedding guests among 60 killed in airstrikes",
        "text": "Witnesses count about 60 dead in three days of airstrikes, "
        "21 of them at a wedding in Moe Bye — five of them children.",
        "art": "flame",
    },
]

LEAD = {
    "tag": "TAIWAN — ELECTIONS",
    "title": "Taiwan turns: opposition sweeps the vote, nuclear power is back",
    "text": "The Kuomintang wins 11 of 22 mayor and county races to the "
    "ruling DPP's 10. In a referendum, voters choose to revive nuclear "
    "power — 7.43 million yes against 4.56 million no, 62 percent — "
    "closing the island's nuclear-free era.",
    "caption": "TAIPEI — KMT 11, DPP 10  •  NUCLEAR: 62% YES",
}


class FrontPage:
    """A 1024x1024 newspaper page and the cursor that fills it."""

    def __init__(self):
        self.image = Image.new("RGB", (SIDE, SIDE), CREAM)
        self.d = ImageDraw.Draw(self.image)
        self.y = 0

    def font(self, name, size):
        return ImageFont.truetype(FONT_FILES[name], size)

    def wrap(self, text, font, width):
        """Greedy word wrap; a long word alone on a line stays whole."""
        lines = []
        for paragraph in text.split("\n"):
            line = ""
            for word in paragraph.split(" "):
                trial = (line + " " + word).strip()
                if not line or self.d.textlength(trial, font=font) <= width:
                    line = trial
                else:
                    lines.append(line)
                    line = word
            if line:
                lines.append(line)
        return lines

    def para(self, x, y, text, font, width, gap=4, color=BLACK):
        for line in self.wrap(text, font, width):
            self.d.text((x, y), line, font=font, fill=color)
            y += font.size + gap
        return y

    def hline(self, y, weight=2, x0=PAD, x1=RIGHT):
        self.d.line([(x0, y), (x1, y)], fill=BLACK, width=weight)
        return y

    def centred(self, y, text, font, color=BLACK):
        width = self.d.textlength(text, font=font)
        self.d.text(((SIDE - width) / 2, y), text, font=font, fill=color)
        return y + font.size

    def frame(self):
        self.d.rectangle([10, 10, SIDE - 11, SIDE - 11], outline=BLACK, width=3)
        self.d.rectangle([18, 18, SIDE - 19, SIDE - 19], outline=BLACK, width=1)

    def masthead(self):
        self.centred(34, "THE WORLD TODAY", self.font("headline", 62))
        self.hline(118, 3)
        self.hline(124, 1)
        self.centred(136, "SUNDAY  •  29 NOVEMBER 2026  •  ONE DAY, ONE PAGE",
                     self.font("bold", 18))
        self.hline(168, 1)
        self.y = 182

    def lead_story(self):
        d = self.d
        d.text((PAD, self.y), LEAD["tag"], font=self.font("bold", 16), fill=RED)
        self.y += 26
        self.y = self.para(PAD, self.y, LEAD["title"],
                           self.font("headline", 40), RIGHT - PAD, gap=2)
        self.y += 6
        self.y = self.para(PAD, self.y, LEAD["text"], self.font("body", 16),
                           RIGHT - PAD, gap=3, color=BODYINK)
        self.y += 12
        top = self.y
        bottom = top + 118
        d.rectangle([PAD, top, RIGHT, bottom], fill=SKY)
        # rising sun, upper right
        d.ellipse([RIGHT - 152, top + 16, RIGHT - 88, top + 80], fill=AMBER)
        # low hills across the band
        d.polygon([(PAD, bottom), (PAD + 250, top + 86), (PAD + 470, bottom)],
                  fill=(24, 42, 80))
        d.polygon([(PAD + 380, bottom), (PAD + 590, top + 68),
                   (PAD + 810, bottom)], fill=(20, 36, 70))
        # ballot box on the left, ballot paper sliding in from above
        bx = PAD + 118
        d.rectangle([bx, bottom - 58, bx + 176, bottom], fill=(224, 210, 184))
        d.rectangle([bx, bottom - 58, bx + 176, bottom - 42], fill=RED)
        d.rectangle([bx + 70, bottom - 50, bx + 106, bottom - 42], fill=BLACK)
        d.rectangle([bx + 70, bottom - 100, bx + 106, bottom - 48],
                    fill=(250, 248, 242))
        d.line([(bx + 78, bottom - 76), (bx + 84, bottom - 68),
                (bx + 100, bottom - 90)], fill=RED, width=4)
        # three voters queuing on the right
        for vx in (PAD + 566, PAD + 646, PAD + 726):
            d.ellipse([vx, top + 64, vx + 26, top + 90], fill=CREAM)
            d.polygon([(vx - 4, bottom), (vx + 2, top + 90),
                       (vx + 24, top + 90), (vx + 30, bottom)], fill=CREAM)
        # dark strip along the bottom so the caption reads over box and voters
        d.rectangle([PAD, bottom - 30, RIGHT, bottom], fill=(20, 36, 70))
        d.text((PAD + 14, bottom - 26), LEAD["caption"],
               font=self.font("bold", 16), fill=(250, 248, 242))
        self.y = bottom + 14
        self.hline(self.y)
        self.y += 14

    def art(self, box, kind):
        """A small pictogram for one story, drawn inside box."""
        d = self.d
        x0, y0, x1, y1 = box
        d.rectangle(box, outline=BLACK, width=1)
        cx = (x0 + x1) // 2
        cy = (y0 + y1) // 2
        if kind == "ballot":
            d.rectangle([x0, y0, x1, y1], fill=(230, 236, 244))
            d.rectangle([x0 + 62, y0 + 34, x0 + 138, y1 - 14], fill=BLUE)
            d.rectangle([x0 + 62, y0 + 34, x0 + 138, y0 + 50], fill=RED)
            d.rectangle([x0 + 76, y0 + 60, x0 + 124, y0 + 70], fill=(255, 255, 255))
            d.line([(x0 + 142, y0 + 58), (x0 + 156, y0 + 74),
                    (x0 + 178, y0 + 42)], fill=RED, width=5)
        elif kind == "school":
            d.rectangle([x0, y0, x1, y1], fill=NIGHT)
            d.ellipse([x1 - 58, y0 + 10, x1 - 18, y0 + 50], fill=(233, 149, 65))
            d.rectangle([x0 + 44, y1 - 36, x0 + 124, y1], fill=(224, 210, 184))
            d.polygon([(x0 + 36, y1 - 36), (x0 + 84, y1 - 58),
                       (x0 + 132, y1 - 36)], fill=RED)
            for px, py, r in [(x0 + 142, y0 + 54, 10), (x0 + 154, y0 + 42, 13),
                              (x0 + 168, y0 + 28, 10)]:
                d.ellipse([px - r, py - r, px + r, py + r], fill=(172, 164, 152))
        elif kind == "ship":
            d.rectangle([x0, y0, x1, y1], fill=(18, 34, 58))
            d.rectangle([x0, y1 - 28, x1, y1 - 20], fill=(32, 62, 102))
            d.rectangle([x0 + 34, cy - 8, x0 + 154, cy + 12], fill=(42, 42, 46))
            d.rectangle([x0 + 120, cy - 24, x0 + 142, cy - 8], fill=(62, 62, 68))
            d.polygon([(x0 + 62, cy - 8), (x0 + 76, cy - 36),
                       (x0 + 90, cy - 8)], fill=(233, 121, 41))
            d.polygon([(x0 + 78, cy - 8), (x0 + 88, cy - 28),
                       (x0 + 98, cy - 8)], fill=(251, 201, 61))
        elif kind == "candle":
            d.rectangle([x0, y0, x1, y1], fill=(40, 34, 44))
            d.rectangle([cx - 9, cy - 6, cx + 9, y1 - 16], fill=(240, 236, 224))
            d.polygon([(cx, y0 + 12), (cx + 11, cy - 14), (cx - 11, cy - 14)],
                      fill=AMBER)
            d.ellipse([cx - 4, cy - 12, cx + 4, cy - 4], fill=(255, 240, 180))
            d.rectangle([x0 + 30, y1 - 16, x1 - 30, y1 - 10], fill=(120, 116, 108))
        elif kind == "drone":
            d.rectangle([x0, y0, x1, y1], fill=NIGHT)
            for sx, sy in [(x0 + 24, y0 + 18), (x1 - 28, y0 + 32),
                           (x0 + 42, y1 - 22), (x1 - 18, y1 - 28)]:
                d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
            d.ellipse([cx - 24, cy - 9, cx + 24, cy + 9], fill=(132, 132, 132))
            for dx, dy in [(-28, -12), (28, -12), (-28, 12), (28, 12)]:
                d.line([(cx + dx, cy + dy), (cx + dx * 0.6, cy + dy * 0.6)],
                       fill=(212, 212, 212), width=3)
                d.ellipse([cx + dx - 8, cy + dy - 2, cx + dx + 8, cy + dy + 2],
                          outline=(255, 255, 255), width=2)
        elif kind == "flame":
            d.rectangle([x0, y0, x1, y1], fill=(26, 22, 30))
            d.polygon([(cx, y0 + 12), (cx + 26, cy + 6), (cx + 12, y1 - 14),
                       (cx - 12, y1 - 14), (cx - 26, cy + 6)],
                      fill=(233, 121, 41))
            d.polygon([(cx, cy - 2), (cx + 14, cy + 12), (cx + 6, y1 - 18),
                       (cx - 6, y1 - 18), (cx - 14, cy + 12)],
                      fill=(251, 201, 61))
            d.ellipse([cx - 6, cy + 8, cx + 6, cy + 20], fill=(255, 240, 180))

    def grid(self):
        """Six stories in three columns and two rows."""
        cols = 3
        gutter = 22
        width = (RIGHT - PAD - (cols - 1) * gutter) // cols
        height = 190
        for i, story in enumerate(STORIES):
            col, row = i % cols, i // cols
            x = PAD + col * (width + gutter)
            top = self.y + row * (height + 14)
            self.art((x, top, x + width, top + 78), story["art"])
            ty = top + 84
            self.d.text((x, ty), story["tag"], font=self.font("bold", 14),
                        fill=RED)
            ty += 20
            ty = self.para(x, ty, story["title"], self.font("headline", 19),
                           width, gap=1)
            self.para(x, ty + 3, story["text"], self.font("body", 13),
                      width, gap=2, color=BODYINK)
        self.y = self.y + 2 * height + 14 + 8

    def footer(self):
        self.hline(self.y)
        self.y += 10
        self.d.text((PAD, self.y),
                    "THE WORLD TODAY  •  Seven stories that defined Sunday, "
                    "29 November 2026.",
                    font=self.font("body", 14), fill=BLACK)
        self.y += 22
        self.d.text((PAD, self.y),
                    "ALSO: Two Italians killed in a Kuwait drone attack  •  "
                    "LA shaken by a 5.0 quake  •  Spain into the Davis Cup final.",
                    font=self.font("body", 13), fill=GREY)
        self.hline(self.y + 26, 1)
        self.d.text((PAD, self.y + 34),
                    "MARKETS (28 NOV CLOSE):  S&P 500  +1.6%   •   Gold $3,652   •   "
                    "Brent crude $95.27   •   Bitcoin $59,300",
                    font=self.font("bold", 15), fill=BLACK)

    def render(self, path="entry.png"):
        self.frame()
        self.masthead()
        self.lead_story()
        self.grid()
        self.footer()
        self.image.save(path, optimize=True)
        print("saved", path, self.image.size)


if __name__ == "__main__":
    FrontPage().render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
