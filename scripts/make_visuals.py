from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1350
OUT = "out"
os.makedirs(OUT, exist_ok=True)

NAVY = (11, 31, 58)
GOLD = (201, 162, 39)
IVORY = (245, 241, 232)
TEAL = (31, 111, 120)
GREY = (120, 130, 150)

title_font = ImageFont.load_default(size=72)
hook_font = ImageFont.load_default(size=44)
body_font = ImageFont.load_default(size=34)
label_font = ImageFont.load_default(size=30)
small_font = ImageFont.load_default(size=26)
big_font = ImageFont.load_default(size=160)

def base():
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 120), fill=NAVY)
    d.text((60, 30), "THE SOVEREIGN GRID", font=label_font, fill=GOLD)
    d.text((60, 70), "Season One - The Silent Handover", font=small_font, fill=IVORY)
    return img, d

def wrap(text, width=34):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        if len(cur) + len(w) + 1 <= width:
            cur = (cur + " " + w).strip()
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_title(d, text, y=170):
    d.text((60, y), text, font=title_font, fill=NAVY)

def draw_hook(d, text, y=300):
    for i, line in enumerate(wrap(text, 26)):
        d.text((60, y + i * 56), line, font=hook_font, fill=TEAL)

def draw_body(d, text, y=980):
    for i, line in enumerate(wrap(text, 34)):
        d.text((60, y + i * 44), line, font=body_font, fill=NAVY)

def draw_footer(d, text):
    d.text((60, H - 80), text, font=small_font, fill=GREY)

# EP 025
img, d = base()
draw_title(d, "EP 025")
draw_hook(d, "A race weekend loses an hour in the gap between the car and the schedule.")
d.text((60, 560), "60", font=big_font, fill=GOLD)
d.text((260, 640), "minutes", font=hook_font, fill=NAVY)
d.text((60, 820), "Session window margin, race weekend", font=label_font, fill=TEAL)
draw_body(d, "The steward watches the session plan and flags the slip before the marshal calls. The race director still decides.")
draw_footer(d, "Source: FIA sporting regulations on session timing, 2025")
img.save(os.path.join(OUT, "episode-025.png"))

# EP 026
img, d = base()
draw_title(d, "EP 026")
draw_hook(d, "A desalination plant loses a day to a membrane that failed quietly.")
d.text((60, 560), "15%", font=big_font, fill=GOLD)
d.text((60, 740), "feed pressure rise before detection", font=hook_font, fill=NAVY)
d.text((60, 820), "Single fouled membrane element", font=label_font, fill=TEAL)
draw_body(d, "The steward reads the pressure log and flags the drift before the alarm sounds. The plant engineer still decides.")
draw_footer(d, "Source: RO membrane fouling study, 2025")
img.save(os.path.join(OUT, "episode-026.png"))

# EP 027
img, d = base()
draw_title(d, "EP 027")
draw_hook(d, "A telecom ring drops a call at the handover, not at the tower.")
d.text((60, 560), "1st", font=big_font, fill=GOLD)
d.text((60, 740), "cause of dropped calls in the ring", font=hook_font, fill=NAVY)
d.text((60, 820), "Handover failure, open RAN urban ring", font=label_font, fill=TEAL)
draw_body(d, "The steward reads the handover log and flags a failing handover before the customer calls. The network engineer still decides.")
draw_footer(d, "Source: Open RAN handover study, 2025")
img.save(os.path.join(OUT, "episode-027.png"))

print("done")
