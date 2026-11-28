"""Paint THE WORLD front page for Saturday, 28 November 2026.

Draws a dense one-page newspaper (1024x1024) from the 35 researched
stories of the day. Deterministic: no network, no clock, no randomness.
Run: python3 paint.py  -> writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 22
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    try:
        return ImageFont.truetype(FONT_DIR + name, size)
    except OSError:
        return ImageFont.load_default()


F_TITLE = font("DejaVuSerif-Bold.ttf", 60)
F_DATE = font("DejaVuSans-Bold.ttf", 18)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 24)
F_LEAD_D = font("DejaVuSans.ttf", 15)
F_HEAD = font("DejaVuSans-Bold.ttf", 12)
F_DECK = font("DejaVuSans.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 12)

# (category, colour, headline, deck)
STORIES = [
    ("WAR", (178, 34, 34), "Russia rains missiles and drones on Ukraine",
     "Zelensky warns of a big assault on the power grid as winter nears."),
    ("WAR", (178, 34, 34), "Ukrainian sea drones sink Russian warship",
     "The ship went down in Benghazi port, Libya; a Russian convoy turned back."),
    ("GULF", (178, 34, 34), "Kuwait air-defence site attacked",
     "Two Italian technicians killed; Kuwait and Italy blame Iran, which denies it."),
    ("GULF", (178, 34, 34), "Houthi missile hits Saudi Aramco refinery",
     "One Nepali worker killed at Jazan; coalition says it hit 50 Houthi targets."),
    ("GULF", (146, 64, 14), "Iran sea mines claimed in Hormuz",
     "Reports disputed; US disables a merchant ship in the Gulf of Oman. Brent near $97."),
    ("GAZA", (178, 34, 34), "Israeli strike kills senior Hamas official",
     "An airstrike in Gaza kills a senior Hamas security figure."),
    ("LEBANON", (30, 64, 175), "Lebanon PM seeks UNIFIL beyond 31 Dec",
     "UN patrol fired on 10 Nov; G7 warns of a security vacuum."),
    ("EU", (30, 64, 175), "EU emergency summit ends in deadlock",
     "No deal on the 2028-2034 budget of about $1.76tn or Ukraine loans of \u20ac45-49bn."),
    ("SPAIN", (30, 64, 175), "Spain heads to snap election tomorrow",
     "Housing, corruption and rail safety dominate Sunday's vote."),
    ("CANADA", (30, 64, 175), "Canada top court backs Quebec symbols ban",
     "Supreme Court upholds the ban on public servants wearing religious symbols."),
    ("ARGENTINA", (21, 128, 61), "Argentina bans central bank from printing money",
     "Milei's law ends money printing by the central bank."),
    ("BELGIUM", (21, 128, 61), "Belgium halts Google data-centre build",
     "Construction stopped over a missing permit."),
    ("MYANMAR", (30, 64, 175), "Myanmar rejects part of ICJ Rohingya ruling",
     "Myanmar rejects part of the court's genocide ruling."),
    ("KENYA", (30, 64, 175), "Kenya cult leader convicted over 123 deaths",
     "Paul Mackenzie found guilty over the deaths of 123 followers."),
    ("PAKISTAN", (234, 88, 12), "Karachi building collapse toll rises to 8",
     "About 10 people still missing after the collapse."),
    ("CONGO", (219, 39, 119), "DRC Ebola cases pass 12,000",
     "About 6,000 dead; conflict hampers the response."),
    ("TURKEY", (30, 64, 175), "Erdogan ratifies Makkah defence pact",
     "Pakistan, Saudi Arabia and Turkey sign the defence pact."),
    ("USA", (234, 88, 12), "Thanksgiving storm floods US East Coast",
     "More than 800,000 customers without power."),
    ("NEW ZEALAND", (30, 64, 175), "New Zealand final results: Luxon 65 of 130",
     "Final election count gives Luxon's coalition 65 of 130 seats."),
    ("ICC", (30, 64, 175), "Duterte ICC trial opens Monday",
     "The Hague hearing on crimes against humanity opens on Monday."),
    ("N. KOREA", (178, 34, 34), "North Korea tests fourth weapon in a month",
     "Pyongyang also denies stealing $6.3bn from Binance."),
    ("CHINA", (21, 128, 61), "China shares jump most in two years",
     "Stocks rally after a State Council meeting led by Li Qiang."),
    ("EGYPT", (234, 88, 12), "Deadly fuel-tanker crash and fire in Egypt",
     "A fuel tanker crash causes a deadly fire."),
    ("SPAIN", (234, 88, 12), "Migrant surge at El Hierro tops 10,000",
     "Spain sends an emergency military unit to the Canary island."),
    ("USA", (30, 64, 175), "US judge orders Voice of America restored",
     "A federal judge orders the broadcaster's funding restored."),
    ("KOREA", (30, 64, 175), "South Korea repatriates North Korean",
     "Seoul sends a North Korean national home."),
    ("ARMENIA", (30, 64, 175), "Russian border guards leave Armenia",
     "Russian border guards depart Armenia."),
    ("ECUADOR", (30, 64, 175), "Ecuador accuses Colombia of bombing its soil",
     "Quito says Colombian forces dropped a bomb on its territory."),
    ("ETHIOPIA", (30, 64, 175), "Ethiopia accuses Eritrea of backing hostile groups",
     "Addis Ababa accuses Asmara of supporting hostile groups."),
    ("IRAQ", (30, 64, 175), "Iraq closes unofficial crossings with Iran",
     "Baghdad shuts unofficial border crossings with Iran."),
    ("FRANCE", (126, 34, 206), "Cyberattack forces AFP offline",
     "France's AFP news agency is knocked offline by a cyberattack."),
    ("JAPAN", (21, 128, 61), "Japan central bank flags AI risks",
     "Bank of Japan warns on AI and digital-money risks."),
    ("SPORT", (13, 148, 136), "Liverpool beat Club Brugge 3-0",
     "Liverpool win 3-0 in the Champions League."),
    ("SCIENCE", (126, 34, 206), "The mystery of the Great Void in Giza",
     "Scientists probe the hidden void in the Great Pyramid."),
    ("UN", (219, 39, 119), "Hunger worsens in 16 hotspots, UN warns",
     "FAO and WFP warn of famine risk in Sudan and South Sudan until May."),
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width."""
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def icon(draw, box, colour):
    """Small white glyph on the coloured band: bars / bolt / cross."""
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2
    w = (x1 - x0) // 2
    h = (y1 - y0) // 2
    kind = (cx + cy) % 3
    if kind == 0:  # bars
        for i, bh in enumerate((h // 2, h, h // 3)):
            bx = x0 + 6 + i * (w // 2)
            draw.rectangle([bx, cy + h // 2 - bh, bx + 8, cy + h // 2], fill="white")
    elif kind == 1:  # bolt
        draw.polygon([(cx + 4, y0 + 4), (cx - 6, cy + 2), (cx - 1, cy + 2),
                      (cx - 4, y1 - 4), (cx + 6, cy - 1), (cx + 1, cy - 1)],
                     fill="white")
    else:  # cross
        draw.rectangle([cx - 3, y0 + 5, cx + 3, y1 - 5], fill="white")
        draw.rectangle([x0 + 5, cy - 3, x1 - 5, cy + 3], fill="white")


def main():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    black = (17, 17, 17)

    # Masthead
    title = "THE WORLD"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 2), title, font=F_TITLE, fill=black)
    d.rectangle([MARGIN, 72, W - MARGIN, 75], fill=black)
    date = "Saturday, 28 November 2026  \u2022  One day in world news  \u2022  35 stories"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 80), date, font=F_DATE, fill=black)
    d.rectangle([MARGIN, 104, W - MARGIN, 106], fill=black)

    # Lead story: full width
    cat, colour, head, deck = STORIES[0]
    ly0, ly1 = 114, 254
    d.rectangle([MARGIN, ly0, MARGIN + 300, ly1], fill=(15, 23, 42))
    # city skyline + missile trails
    base = ly1
    for bx, bh in [(MARGIN + 12, 70), (MARGIN + 52, 110), (MARGIN + 96, 85),
                   (MARGIN + 140, 120), (MARGIN + 190, 75), (MARGIN + 235, 100)]:
        d.rectangle([bx, base - bh, bx + 38, base], fill=(51, 65, 85))
        for wy in range(base - bh + 10, base - 8, 18):
            d.rectangle([bx + 8, wy, bx + 14, wy + 8], fill=(253, 224, 71))
            d.rectangle([bx + 22, wy, bx + 28, wy + 8], fill=(253, 224, 71))
    d.line([MARGIN + 40, ly0 + 26, MARGIN + 150, ly0 + 84], fill=(248, 113, 113), width=4)
    d.line([MARGIN + 210, ly0 + 18, MARGIN + 120, ly0 + 96], fill=(248, 113, 113), width=4)
    d.ellipse([MARGIN + 146, ly0 + 80, MARGIN + 154, ly0 + 88], fill=(254, 240, 138))
    d.text((MARGIN + 12, ly0 + 8), "KYIV  \u2022  NIGHT STRIKE", font=F_TAG, fill=(254, 240, 138))
    tx = MARGIN + 316
    d.text((tx, ly0 + 2), "UKRAINE", font=F_TAG, fill=colour)
    y = ly0 + 22
    for ln in wrap(d, head, F_LEAD_H, W - MARGIN - tx):
        d.text((tx, y), ln, font=F_LEAD_H, fill=black)
        y += 30
    y += 4
    for ln in wrap(d, deck, F_LEAD_D, W - MARGIN - tx):
        d.text((tx, y), ln, font=F_LEAD_D, fill=(51, 51, 51))
        y += 19
    d.text((tx, ly1 - 24), "Missiles and 113 drones overnight \u2014 grid braced for winter.",
           font=F_DECK, fill=(100, 100, 100))
    d.rectangle([MARGIN, ly1 + 8, W - MARGIN, ly1 + 10], fill=black)

    # Grid: 5 cols x 7 rows for the other 34 stories + 1 markets box
    cols, rows = 5, 7
    gx0, gy0 = MARGIN, ly1 + 20
    gw = (W - 2 * MARGIN - (cols - 1) * 8) // cols
    gh = (H - 28 - gy0 - (rows - 1) * 8) // rows
    items = STORIES[1:]
    for idx in range(cols * rows):
        r, c = divmod(idx, cols)
        x0 = gx0 + c * (gw + 8)
        y0 = gy0 + r * (gh + 8)
        x1, y1 = x0 + gw, y0 + gh
        if idx < len(items):
            cat, colour, head, deck = items[idx]
            d.rectangle([x0, y0, x1, y0 + 22], fill=colour)
            icon(d, [x0, y0, x0 + 34, y0 + 22], colour)
            d.text((x0 + 38, y0 + 5), cat, font=F_TAG, fill="white")
            yy = y0 + 27
            for ln in wrap(d, head, F_HEAD, gw - 8)[:3]:
                d.text((x0 + 2, yy), ln, font=F_HEAD, fill=black)
                yy += 14
            for ln in wrap(d, deck, F_DECK, gw - 8)[:2]:
                d.text((x0 + 2, yy), ln, font=F_DECK, fill=(64, 64, 64))
                yy += 12
        else:
            d.rectangle([x0, y0, x1, y1], fill=(243, 244, 246))
            d.text((x0 + 8, y0 + 8), "MARKETS", font=F_TAG, fill=black)
            yy = y0 + 28
            for ln in ["Brent crude near $97", "a barrel as Gulf", "tensions rise."]:
                d.text((x0 + 8, yy), ln, font=F_DECK, fill=(64, 64, 64))
                yy += 14
        d.rectangle([x0, y0, x1, y1], outline=(203, 213, 225), width=1)

    d.text((MARGIN, H - 22), "THE WORLD \u2014 Saturday, 28 November 2026 \u2014 35 stories from every region.",
           font=F_FOOT, fill=(100, 100, 100))
    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
