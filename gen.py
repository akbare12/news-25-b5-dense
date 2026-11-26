#!/usr/bin/env python3
"""news-image-20261125, trial b5, DENSE control. 1024x1024, PIL only, deterministic. 50 stories."""
import os
from PIL import Image, ImageDraw, ImageFont
W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
PAPER, INK, NAVY, RED, GREY, TEAL, GOLD = (245, 240, 230), (20, 24, 34), (18, 38, 66), (192, 0, 32), (110, 110, 108), (0, 110, 110), (176, 132, 0)
SB, S, SR = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(p, s):
    try: return ImageFont.truetype(p, s)
    except Exception: return ImageFont.load_default()
img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
def T(x, y, s, f, c=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=c, anchor=anchor)
def wrap(s, f, w):
    out, cur = [], ""
    for wd in s.split():
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) <= w or not cur: cur = t
        else: out.append(cur); cur = wd
    if cur: out.append(cur)
    return out
def para(x, y, lines, f, c=INK, lh=None, maxn=4):
    lh = lh or int(f.size * 1.18)
    for i, ln in enumerate(lines[:maxn]): T(x, y + i * lh, ln, f, c)
    return y + min(len(lines), maxn) * lh
def chip(x, y, s, bg, fg=(255, 255, 255), fs=10):
    f = F(SR, fs); tw = d.textlength(s, font=f) + 10
    d.rounded_rectangle([x, y, x + tw, y + fs + 8], radius=3, fill=bg); T(x + 5, y + 4, s, f, fg); return x + tw
def badge(x, y, n, r=14, bg=RED):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=bg, outline=(255, 255, 255), width=2)
    T(x + r, y + r, str(n), F(SR, 15), (255, 255, 255), anchor="mm")
# --- DATA: (num, region, kicker, headline, deck, why, source, certainty, lat, lon) ---
HERO = [
 (1, "GLOBAL", "WASHINGTON / TRADE", "Trump hits 14 partners with new tariffs", "China 20%, EU 15%, Vietnam 20% after an 8-month probe. Duties may start in January.", "WHY IT MATTERS: Two of the top US trade partners face duties.", "Reuters · USTR", "OFFICIAL", 38.90, -77.04),
 (2, "EAST ASIA", "SEOUL / MARKETS", "AI doubts sink Asian chip stocks", "Kospi -6.2% to 4,697.51; Samsung -9.9%, Hynix -11.1%. Foreigners sold 1.95tn won.", "WHY IT MATTERS: Doubts grow that AI spending will pay off.", "Reuters · KRX", "REPORTED", 37.57, 126.98),
 (3, "EAST ASIA", "JIUQUAN, CHINA / SPACE", "First foreign astronaut boards Tiangong", "Zeeshan Ali, 40, docks 11:56 after an 08:18 launch. First foreigner on Tiangong.", "WHY IT MATTERS: China's station takes its first foreign astronaut.", "Xinhua · BBC", "OFFICIAL", 40.96, 100.29)]
CARDS = [
 (4, "MIDDLE EAST", "RAS TANURA · SAUDI ARABIA", "Houthis strike Saudi refinery and capital", "4 drones downed; Brent +3.5% on strike fears.", "Reuters · SPA", "REPORTED", 26.64, 50.16),
 (5, "MIDDLE EAST", "STRAIT OF HORMUZ", "Two tankers hit mines in Hormuz", "IRGC says 2 tankers hit mines; no names given.", "Reuters · IRNA", "CLAIM", 26.50, 56.30),
 (6, "AFRICA", "CAIRO · EGYPT", "Fuel tanker blast kills 31 in Cairo", "Tanker overturns in Warraq; fire hits 27 vehicles.", "AP · CNN", "REPORTED", 30.05, 31.25),
 (7, "SOUTH AMERICA", "CARTAGENA · COLOMBIA", "76 hostages freed in supermarket siege", "Troops storm Exito at 01:30; all freed unharmed.", "Reuters · BBC", "OFFICIAL", 10.40, -75.51),
 (8, "MIDDLE EAST", "GAZA CITY · GAZA", "Israel kills Hamas security chief", "Abuelouf, 47, wife and 2 daughters die in Shati.", "Reuters", "REPORTED", 31.50, 34.47),
 (9, "OCEANIA", "CANBERRA · PACIFIC", "Australia signs Solomons pact", "$740m over 10 years; no foreign bases allowed.", "PM.gov.au", "OFFICIAL", -9.65, 160.06),
 (10, "NORTH AMERICA", "WALL STREET · USA", "S&P puts Nvidia on downgrade watch", "S&P puts AA on watch; shares -3.9% to $149.30.", "Reuters", "REPORTED", 37.37, -121.96),
 (11, "NORTH AMERICA", "NEW YORK · USA", "Macy's parade delayed, a first", "100th parade moves to Sat 28 Nov; gusts 50-65 mph.", "Reuters · AP", "OFFICIAL", 40.71, -74.01),
 (12, "NORTH AMERICA", "WASHINGTON · USA", "US GDP revised up to 4.3% in Q3", "Growth revised up to 4.3%; confidence 2-year high.", "Reuters", "REPORTED", 41.88, -87.63),
 (13, "EUROPE", "MADRID · SPAIN", "Abrego Garcia lands in Spain, free", "'I am leaving with my freedom,' says Garcia, 31.", "Reuters · CNN", "REPORTED", 40.42, -3.70),
 (14, "NORTH AMERICA", "MIDDLETOWN · IOWA", "Army blows up 9,500 lbs of explosive", "9,500 lbs blown up; EPA finds 0.0 lead in air.", "AP · WSJ", "OFFICIAL", 40.82, -91.26),
 (15, "SOUTHEAST ASIA", "BOGOR · INDONESIA", "9 dead, 17 trapped in Bogor gold mine", "9 dead, 17 trapped in 100 m shaft; rescue goes on.", "AP · Reuters", "REPORTED", -6.60, 106.79)]
# --- ALSO: (region, text, certainty-letter) ---
ALSO = [
 ("MIDDLE EAST", "Hodeidah: coalition strikes Yemen's main Red Sea port (SPA)", "R"),
 ("MIDDLE EAST", "Jeddah: drones destroyed near the city (SPA)", "R"),
 ("MIDDLE EAST", "Jazan: minor damage at port after strikes (SPA)", "R"),
 ("MIDDLE EAST", "Riyadh: missiles fired at capital intercepted (SPA)", "R"),
 ("MIDDLE EAST", "Hormuz: Iran claims a third tanker hit a mine (Fars)", "CL"),
 ("MIDDLE EAST", "Tehran: US tells citizens to leave Iran at once (US Embassy)", "R"),
 ("GLOBAL", "Tariffs: Vietnam 20%, India 17%, Indonesia 18% (USTR)", "C"),
 ("GLOBAL", "Tariffs: Brazil's Embraer jets face a 10% duty (USTR)", "C"),
 ("GLOBAL", "Tariffs: 62% of voters say they hurt the economy (Ipsos)", "R"),
 ("GLOBAL", "Tariffs: hearing set for 25 Jan; duties may start in Jan (USTR)", "C"),
 ("GLOBAL", "Tariffs: Singapore 10%, the lowest of the 14 (USTR)", "C"),
 ("GLOBAL", "Markets: Brent +3.5% to $94.81; WTI up 2% (Reuters)", "R"),
 ("NORTH AMERICA", "Markets: S&P 500 closes down 0.25% on tariff news (Reuters)", "R"),
 ("NORTH AMERICA", "Macy's: Mayor Mamdani to miss parade after foot surgery (AP)", "R"),
 ("NORTH AMERICA", "Macy's: balloons grounded if gusts top 34 mph (NWS)", "C"),
 ("NORTH AMERICA", "Iowa: FEMA all-clear; residents within 20 miles sheltered (AP)", "C"),
 ("NORTH AMERICA", "Nvidia: value falls from over $5tn to $3.6tn (Reuters)", "R"),
 ("NORTH AMERICA", "Nvidia: shares down 38% since 6 Oct peak of $239 (Reuters)", "R"),
 ("NORTH AMERICA", "Economy: consumer confidence at a 2-year high (Reuters)", "R"),
 ("EAST ASIA", "Chips: sidecar triggered 09:08 as Kospi plunged (KRX)", "C"),
 ("EAST ASIA", "Chips: foreign investors sold net 1.95tn won (KRX)", "C"),
 ("EAST ASIA", "Shenzhou-24: China's 18th crewed spaceflight (Xinhua)", "C"),
 ("EAST ASIA", "Shenzhou-24: Cmdr Tang Hongbo makes his 3rd Tiangong visit (Xinhua)", "C"),
 ("EAST ASIA", "Shenzhou-24: Ali returns aboard Shenzhou-23 (Xinhua)", "C"),
 ("MIDDLE EAST", "Gaza: second strike kills 1 in Karama (Reuters)", "R"),
 ("MIDDLE EAST", "Gaza: Abuelouf is 2nd Hamas security chief killed in 24h (Reuters)", "R"),
 ("AFRICA", "Cairo: 39 ambulances sent; toll may still rise (Health Min.)", "R"),
 ("AFRICA", "Sudan: RSF strikes reported, 19 civilians dead (Emergency Lawyers)", "R"),
 ("AFRICA", "Libya: LNA vows retaliation after warship deaths (Reuters)", "R"),
 ("SOUTH AMERICA", "Cartagena: 10 hostages freed on Tuesday before storming (BBC)", "R"),
 ("SOUTH AMERICA", "Cartagena: airport flights briefly diverted to Barranquilla (AFP)", "R"),
 ("SOUTH AMERICA", "Cartagena: President De La Espriella announces rescue (AFP)", "R"),
 ("OCEANIA", "Solomons: $670m grants + $70m loans over 10 years (DFAT)", "C"),
 ("OCEANIA", "Solomons: 2022 China pact set to lapse in early 2027 (Reuters)", "R"),
 ("EUROPE", "Abrego Garcia: stay in Spain is temporary, lawyer says (Reuters)", "R")]
NUMBERS = [("-6.2%", "KOSPI, SEOUL"), ("550,000", "BPD, RAS TANURA"), ("76", "HOSTAGES FREED"), ("31", "KILLED, CAIRO"), ("9", "DEAD, BOGOR MINE"), ("$149.30", "NVDA CLOSE")]
UTC = [("00:18", "Shenzhou lifts off"), ("03:56", "Shenzhou docks"), ("06:30", "Cartagena stormed"), ("09:08", "Kospi sidecar"), ("15:00", "Iowa blast"), ("21:00", "Riyadh blast heard")]
ALL = HERO + CARDS + [(16 + i, r, "", "", h, "", "", "", 0, 0) for i, (r, h, _) in enumerate(ALSO)]
REGIONS = {}
for _, r, *_ in ALL: REGIONS[r] = REGIONS.get(r, 0) + 1
TOTAL = len(ALL); NREG = len(REGIONS)
RCOL = {"MIDDLE EAST": (192, 60, 40), "NORTH AMERICA": (30, 80, 140), "EAST ASIA": (176, 60, 0), "SOUTH AMERICA": (0, 130, 90), "AFRICA": (120, 70, 130), "EUROPE": (90, 90, 160), "OCEANIA": (0, 110, 110), "SOUTH ASIA": (190, 90, 20), "SOUTHEAST ASIA": (60, 140, 60), "GLOBAL": (90, 90, 90)}
# --- TOP: kicker, masthead, sub-kicker ---
d.rectangle([0, 0, W, 23], fill=NAVY)
T(10, 12, "THE WORLD IN ONE DAY", F(SR, 11), (255, 255, 255))
T(W - 10, 12, f"{TOTAL} STORIES · {NREG} REGIONS · EVERY ONE DATED WEDNESDAY 25 NOVEMBER 2026", F(SR, 11), (255, 255, 255), anchor="ra")
T(10, 30, "Wednesday, 25 November 2026", F(SB, 46), NAVY)
d.line([10, 92, W - 10, 92], fill=INK, width=1)
T(10, 100, "Tariffs hit 14 · Kospi sinks 6.2% · First foreigner docks at Tiangong", F(SB, 16), RED)
# --- NUMBERS strip ---
y0 = 124
for i, (v, lab) in enumerate(NUMBERS):
    x = 10 + i * 168
    T(x, y0 + 26, v, F(SR, 28), RED)
    para(x + 2, y0 + 2, wrap(lab, F(S, 10), 150), F(S, 10), GREY, lh=12)
    if i: d.line([x - 6, y0 + 4, x - 6, y0 + 48], fill=(200, 195, 185), width=1)
d.line([10, 182, W - 10, 182], fill=(200, 195, 185), width=1)
# --- UTC strip ---
d.rectangle([10, 186, W - 10, 206], fill=NAVY)
chip(16, 189, "WEDNESDAY IN UTC", RED, fs=9)
for i, (t, ev) in enumerate(UTC):
    x = 170 + i * 142
    T(x, 196, t, F(SR, 11), GOLD)
    T(x + 38, 197, ev, F(S, 10), (255, 255, 255))
# --- region bar ---
x = 10; bw = W - 20
for r, n in REGIONS.items():
    wseg = bw * n / TOTAL
    d.rectangle([x, 210, x + wseg - 1, 230], fill=RCOL[r])
    lab = f"{r} {n}"
    if d.textlength(lab, font=F(SR, 9)) <= wseg - 4:
        T(x + wseg / 2, 220, lab, F(SR, 9), (255, 255, 255), anchor="mm")
    elif wseg >= 14:
        T(x + wseg / 2, 220, str(n), F(SR, 9), (255, 255, 255), anchor="mm")
    x += wseg
# --- SCENES (flat vector drawings) ---
CBADGE = {4: "4 DRONES", 5: "2 TANKERS", 6: "31 DEAD", 7: "76 FREED", 8: "SHATI CAMP", 9: "$740M", 10: "-3.9%", 11: "100TH", 12: "+4.3%", 13: "FREE", 14: "9,500 LBS", 15: "9 TRAPPED"}
def scene(x, y, w, h, kind):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    sky = {"refinery": (250, 200, 120), "tanker": (250, 170, 90), "tariff": (200, 220, 250), "fire": (250, 120, 60), "hostage": (200, 210, 230), "chip": (30, 40, 70), "blast": (250, 200, 100), "rocket": (20, 30, 60), "pact": (180, 220, 200), "gaza": (220, 200, 170), "parade": (190, 210, 250), "gdp": (210, 235, 210), "madrid": (250, 210, 150), "mine": (120, 100, 80), "chipdown": (30, 40, 70)}[kind]
    d.rectangle([x, y, x + w, y + int(h * 0.62)], fill=sky)
    if kind == "refinery":
        for i, bx in enumerate([0.05, 0.30, 0.55, 0.78]): d.rectangle([x + w * bx, y + h * 0.35, x + w * (bx + 0.18), y + h * 0.85], fill=(70, 70, 80)); d.polygon([(x + w * bx, y + h * 0.35), (x + w * (bx + 0.09), y + h * 0.12), (x + w * (bx + 0.18), y + h * 0.35)], fill=(50, 50, 60))
        d.ellipse([x + w * 0.42, y + h * 0.05, x + w * 0.58, y + h * 0.28], fill=(255, 90, 0)); d.polygon([(x + w * 0.60, y + h * 0.10), (x + w * 0.72, y + h * 0.05), (x + w * 0.66, y + h * 0.22)], fill=(40, 40, 50))
    elif kind == "tanker":
        d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(30, 90, 140)); d.rectangle([x + w * 0.10, y + h * 0.45, x + w * 0.85, y + h * 0.68], fill=(150, 40, 30)); d.rectangle([x + w * 0.62, y + h * 0.28, x + w * 0.78, y + h * 0.45], fill=(230, 230, 230))
        for fx in (0.25, 0.45, 0.65): d.polygon([(x + w * fx, y + h * 0.45), (x + w * (fx + 0.06), y + h * 0.18), (x + w * (fx + 0.12), y + h * 0.45)], fill=(255, 140, 0))
        d.ellipse([x + w * 0.05, y + h * 0.70, x + w * 0.13, y + h * 0.78], fill=(20, 20, 30))
    elif kind == "tariff":
        for i in range(3): d.rectangle([x + w * 0.06, y + h * (0.55 + i * 0.14), x + w * 0.55, y + h * (0.66 + i * 0.14)], fill=[(192, 0, 32), (18, 38, 66), (0, 110, 110)][i])
        T(x + w * 0.62, y + h * 0.30, "20%", F(SR, int(h * 0.42)), RED)
    elif kind in ("fire", "blast"):
        for fx in (0.2, 0.45, 0.7): d.polygon([(x + w * fx, y + h * 0.85), (x + w * (fx + 0.08), y + h * 0.15), (x + w * (fx + 0.16), y + h * 0.85)], fill=(255, 120, 0) if fx != 0.45 else (255, 200, 0))
        d.rectangle([x, y + h * 0.85, x + w, y + h], fill=(40, 40, 40))
    elif kind == "rocket":
        d.rectangle([x + w * 0.42, y + h * 0.25, x + w * 0.58, y + h * 0.65], fill=(230, 230, 230)); d.polygon([(x + w * 0.42, y + h * 0.25), (x + w * 0.50, y + h * 0.05), (x + w * 0.58, y + h * 0.25)], fill=(255, 60, 60)); d.polygon([(x + w * 0.42, y + h * 0.65), (x + w * 0.50, y + h * 0.90), (x + w * 0.58, y + h * 0.65)], fill=(255, 140, 0)); d.polygon([(x + w * 0.42, y + h * 0.55), (x + w * 0.30, y + h * 0.75), (x + w * 0.42, y + h * 0.68)], fill=(200, 200, 200)); d.polygon([(x + w * 0.58, y + h * 0.55), (x + w * 0.70, y + h * 0.75), (x + w * 0.58, y + h * 0.68)], fill=(200, 200, 200)); d.ellipse([x + w * 0.46, y + h * 0.32, x + w * 0.54, y + h * 0.40], fill=(0, 110, 110)); d.ellipse([x + w * 0.08, y + h * 0.10, x + w * 0.14, y + h * 0.16], fill=(255, 255, 255)); d.ellipse([x + w * 0.80, y + h * 0.30, x + w * 0.86, y + h * 0.36], fill=(255, 255, 255))
    elif kind in ("chip", "chipdown"):
        d.rectangle([x + w * 0.30, y + h * 0.25, x + w * 0.70, y + h * 0.75], fill=(0, 110, 110))
        for i in range(4): d.line([x + w * (0.30 + i * 0.13), y + h * 0.15, x + w * (0.30 + i * 0.13), y + h * 0.25], fill=(200, 200, 200), width=3)
        if kind == "chipdown":
            d.line([(x + w * 0.08, y + h * 0.25), (x + w * 0.35, y + h * 0.35), (x + w * 0.60, y + h * 0.30), (x + w * 0.92, y + h * 0.70)], fill=(255, 60, 60), width=4)
        else: T(x + w * 0.5, y + h * 0.42, "$", F(SR, int(h * 0.4)), (255, 255, 255), anchor="mm")
    elif kind == "hostage":
        d.rectangle([x + w * 0.10, y + h * 0.30, x + w * 0.90, y + h * 0.85], fill=(230, 60, 60)); d.rectangle([x + w * 0.18, y + h * 0.42, x + w * 0.42, y + h * 0.72], fill=(255, 255, 255)); d.rectangle([x + w * 0.52, y + h * 0.42, x + w * 0.76, y + h * 0.72], fill=(255, 255, 255)); T(x + w * 0.12, y + h * 0.32, "EXIT", F(SR, int(h * 0.16)), (255, 255, 255))
    elif kind == "pact":
        d.rectangle([x + w * 0.15, y + h * 0.35, x + w * 0.85, y + h * 0.70], fill=(255, 255, 255), outline=NAVY, width=2); d.line([x + w * 0.55, y + h * 0.50, x + w * 0.75, y + h * 0.62], fill=RED, width=3)
    elif kind == "gaza":
        for i, bx in enumerate([0.08, 0.38, 0.68]): d.rectangle([x + w * bx, y + h * (0.30 + i * 0.08), x + w * (bx + 0.22), y + h * 0.88], fill=(120, 110, 100))
        d.polygon([(x + w * 0.45, y + h * 0.10), (x + w * 0.55, y + h * 0.30), (x + w * 0.50, y + h * 0.55)], fill=(90, 90, 90))
    elif kind == "parade":
        d.ellipse([x + w * 0.30, y + h * 0.15, x + w * 0.70, y + h * 0.60], fill=(255, 180, 40)); d.ellipse([x + w * 0.38, y + h * 0.25, x + w * 0.48, y + h * 0.40], fill=(255, 255, 255)); d.ellipse([x + w * 0.55, y + h * 0.25, x + w * 0.65, y + h * 0.40], fill=(255, 255, 255)); d.rectangle([x + w * 0.10, y + h * 0.70, x + w * 0.90, y + h * 0.78], fill=(60, 60, 70))
    elif kind == "gdp":
        pts = [(0.05, 0.75), (0.25, 0.65), (0.45, 0.70), (0.65, 0.40), (0.85, 0.25), (0.95, 0.15)]; d.line([(x + w * a, y + h * b) for a, b in pts], fill=(0, 130, 60), width=4, joint="curve"); d.polygon([(x + w * 0.85, y + h * 0.25), (x + w * 0.97, y + h * 0.15), (x + w * 0.88, y + h * 0.32)], fill=(0, 130, 60))
    elif kind == "madrid":
        d.rectangle([x + w * 0.35, y + h * 0.25, x + w * 0.65, y + h * 0.85], fill=(180, 40, 40)); d.rectangle([x + w * 0.42, y + h * 0.55, x + w * 0.58, y + h * 0.85], fill=(60, 40, 30)); d.polygon([(x + w * 0.42, y + h * 0.40), (x + w * 0.50, y + h * 0.20), (x + w * 0.58, y + h * 0.40)], fill=(255, 200, 0))
    elif kind == "mine":
        d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(90, 70, 50)); d.rectangle([x + w * 0.40, y + h * 0.15, x + w * 0.60, y + h * 0.85], fill=(40, 30, 20)); d.ellipse([x + w * 0.42, y + h * 0.20, x + w * 0.58, y + h * 0.36], fill=(255, 200, 0)); d.line([x + w * 0.15, y + h * 0.85, x + w * 0.40, y + h * 0.55], fill=(200, 200, 200), width=3); d.line([x + w * 0.85, y + h * 0.85, x + w * 0.60, y + h * 0.55], fill=(200, 200, 200), width=3)
KINDS = {1: "tariff", 2: "chipdown", 3: "rocket", 4: "refinery", 5: "tanker", 6: "fire", 7: "hostage", 8: "gaza", 9: "pact", 10: "chip", 11: "parade", 12: "gdp", 13: "madrid", 14: "blast", 15: "mine"}
CCOL = {"CLAIM": (192, 0, 32), "OFFICIAL": (0, 130, 60), "REPORTED": NAVY}
# --- HERO PANELS ---
def hero_panel(x, w, it):
    n, reg, kick, head, deck, why, src, cert, la, lo = it
    y = 236
    scene(x, y, w, 103, KINDS[n])
    badge(x + 8, y + 8, n); chip(x + w - 78, y + 10, cert, CCOL[cert], fs=10)
    T(x, y + 108, kick, F(SR, 12), RED)
    para(x, y + 124, wrap(head, F(SR, 24), w), F(SR, 24), lh=28)
    para(x, y + 190, wrap(deck, F(S, 12), w), F(S, 12), lh=14)
    T(x, y + 220, why, F(S, 10), GREY)
    T(x, y + 234, src + "  ·  " + reg, F(S, 10), GREY)
for i, it in enumerate(HERO):
    hero_panel(10 + i * 340, 328, it)
# --- CARD PANELS (2 rows x 6) ---
def card_panel(x, y, it):
    n, reg, kick, head, deck, src, cert, la, lo = it
    w = 160
    scene(x, y, w, 45, KINDS[n])
    d.rectangle([x, y + 31, x + w, y + 45], fill=(18, 38, 66))
    T(x + 5, y + 35, CBADGE[n], F(SR, 10), (255, 255, 255))
    badge(x + 6, y + 6, n, r=12); chip(x + w - 68, y + 6, cert, CCOL[cert], fs=9)
    T(x, y + 50, kick, F(SR, 10), RED)
    para(x, y + 64, wrap(head, F(SR, 13), w), F(SR, 13), lh=16, maxn=2)
    para(x, y + 100, wrap(deck, F(S, 10), w), F(S, 10), lh=12)
    T(x, y + 128, src, F(S, 9), GREY)
for i, it in enumerate(CARDS):
    card_panel(10 + (i % 6) * 168, 486 + (i // 6) * 148, it)
# --- SECTION HEADERS ---
T(10, 786, "WHERE IT HAPPENED", F(SR, 13), NAVY)
T(10 + d.textlength("WHERE IT HAPPENED", font=F(SR, 13)) + 6, 788, "— pins 1–15", F(S, 11), GREY)
T(345, 786, f"ALSO ON WEDNESDAY 25 NOVEMBER — STORIES 16–{TOTAL}", F(SR, 13), NAVY)
# --- MAP (equirectangular, lat 75..-55, lon -180..180) ---
MX, MY, MW, MH = 8, 800, 327, 115
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(222, 232, 238), outline=NAVY, width=1)
def mp(la, lo):
    return (MX + (lo + 180) / 360 * MW, MY + (75 - la) / 130 * MH)
LAND = [[(70, -168), (70, -140), (60, -125), (49, -124), (49, -95), (60, -85), (55, -75), (45, -70), (35, -75), (30, -85), (25, -97), (20, -105), (15, -95), (10, -85), (8, -80), (20, -100), (30, -115), (60, -165)], [(10, -80), (5, -77), (-5, -80), (-18, -70), (-30, -70), (-40, -72), (-52, -70), (-40, -62), (-25, -48), (-10, -38), (0, -50), (5, -60), (8, -72)], [(35, -10), (43, -9), (48, -5), (50, 0), (55, 5), (60, 10), (70, 20), (70, 30), (60, 30), (55, 20), (45, 28), (40, 23), (36, 15), (38, 10), (35, -5)], [(35, -5), (32, -15), (20, -17), (10, -15), (5, -8), (0, 9), (-10, 13), (-20, 12), (-30, 18), (-35, 20), (-25, 32), (-15, 40), (-5, 40), (5, 42), (12, 43), (20, 37), (30, 32), (32, 20), (35, 10)], [(70, 35), (70, 60), (70, 100), (70, 140), (70, 180), (60, 180), (55, 160), (50, 140), (45, 135), (40, 125), (35, 120), (25, 110), (20, 105), (10, 100), (5, 100), (10, 95), (20, 90), (25, 80), (20, 75), (15, 75), (8, 77), (20, 72), (25, 65), (25, 57), (28, 50), (30, 48), (35, 55), (40, 50), (42, 40), (45, 38), (50, 40), (55, 35), (60, 30), (65, 30)], [(-12, 114), (-20, 114), (-25, 113), (-32, 116), (-38, 145), (-35, 150), (-28, 153), (-20, 148), (-12, 142), (-10, 130), (-12, 122)]]
for poly in LAND:
    d.polygon([mp(la, lo) for la, lo in poly], fill=(150, 165, 175), outline=(90, 105, 120))
for it in HERO + CARDS:
    n, la, lo = it[0], it[-2], it[-1]
    px, py = mp(la, lo)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=1)
    T(px, py, str(n), F(SR, 9), (255, 255, 255), anchor="mm")
# --- ALSO (2 cols, single-line items, certainty letter) ---
def trunc(s, f, w):
    while s and d.textlength(s + "…", font=f) > w: s = s.rsplit(" ", 1)[0]
    return s + ("…" if d.textlength(s, font=f) > w else "")
fA = F(S, 8); fAN = F(SR, 8)
for i, (r, h, cl) in enumerate(ALSO):
    col, row = i // 18, i % 18
    x = 345 + col * 335; y = 800 + row * 8
    T(x, y, f"{16 + i}.", fAN, RCOL[r])
    T(x + 22, y, trunc(h, fA, 295), fA)
    T(x + 322, y, cl, fAN, RCOL[r])
# --- LEGEND ---
ly = 946
chip(10, ly, "HOW SURE", NAVY, fs=10)
T(90, ly + 2, "OFFICIAL = on the record   ·   REPORTED = carried by wires or officials   ·   CLAIM = one side's account, unverified", F(S, 10))
# --- DATE CHECK ---
d.rectangle([10, 958, W - 10, 1012], outline=RED, width=2)
d.rectangle([10, 958, 135, 1012], fill=RED)
T(72, 985, "DATE CHECK", F(SR, 13), (255, 255, 255), anchor="mm")
dc = ["Left out — happened other days. Mon 23 Nov: Huawei guilty on 10 of 12 counts · Chen Jining probed · Huang reinstated · 3 tankers hit mines.",
      "Tue 24 Nov: PIF Tower hit, 11 hurt · Naeem Abu Nahel killed · Sudan RSF, 19 dead (reported Wed). Sun 22 Nov: COP31 ends with no deal."]
T(145, 968, dc[0], F(S, 12)); T(145, 986, dc[1], F(S, 12))
T(145, 1004, "Compiled after Wednesday ended in UTC · Pictures drawn in code, not photos", F(S, 10), GREY)
T(W // 2, 1019, "Sources: Reuters · AP · BBC · CNN · Xinhua · SPA · USTR · KRX · PM.gov.au", F(S, 8), GREY, anchor="ma")
img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT))
