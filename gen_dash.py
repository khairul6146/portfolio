#!/usr/bin/env python3
"""Generate 4 Power BI-style dashboard mockup images (dark theme, KPI cards, charts)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1200, 700
# dark dashboard palette (Power BI dark-ish)
BG = (16, 20, 28)
CARD = (28, 34, 46)
CARD_LN = (48, 56, 72)
TXT = (232, 238, 245)
MUT = (148, 168, 192)
AMB = (245, 166, 35)
CYAN = (56, 160, 210)
GREEN = (52, 199, 123)
RED = (235, 90, 90)

def font(sz, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def rounded(d, xy, r, fill, outline=None):
    d.rounded_rectangle(xy, radius=r, fill=fill, outline=outline)

def kpi_card(d, x, y, w, h, label, value, sub, color=AMB):
    rounded(d, (x, y, x+w, y+h), 10, CARD, CARD_LN)
    d.text((x+18, y+14), label, font=font(15), fill=MUT)
    d.text((x+18, y+38), value, font=font(34, True), fill=color)
    d.text((x+18, y+h-30), sub, font=font(13), fill=MUT)

def xlabels(d, x, y, w, labels):
    step = (w-60)/(len(labels)-1)
    for i, lb in enumerate(labels):
        d.text((x+20+i*step-6, y), lb, font=font(10), fill=MUT)

def line_chart(d, x, y, w, h, pts, color=CYAN, title="", fill=True):
    rounded(d, (x, y, x+w, y+h), 10, CARD, CARD_LN)
    if title:
        d.text((x+16, y+12), title, font=font(15, True), fill=TXT)
    cy, ch = y+42, h-70
    n = len(pts)
    lo, hi = min(pts), max(pts)
    rng = (hi-lo) or 1
    coords = [(x+20 + i*(w-60)/(n-1), cy+ch - (p-lo)/rng*ch) for i, p in enumerate(pts)]
    if fill:
        poly = [(coords[0][0], cy+ch)] + coords + [(coords[-1][0], cy+ch)]
        d.polygon(poly, fill=tuple(int(c*0.25) for c in color))
    d.line(coords, fill=color, width=4, joint="curve")
    for px, py in coords[::max(1, n//6)]:
        d.ellipse((px-4, py-4, px+4, py+4), fill=color)
    # baseline
    d.line((x+20, cy+ch, x+w-40, cy+ch), fill=CARD_LN, width=1)

def bar_chart(d, x, y, w, h, labels, vals, colors, title=""):
    rounded(d, (x, y, x+w, y+h), 10, CARD, CARD_LN)
    if title:
        d.text((x+16, y+12), title, font=font(15, True), fill=TXT)
    cy, ch = y+46, h-86
    bw = (w-60) // len(vals)
    mx = max(vals) or 1
    for i, (v, c, lb) in enumerate(zip(vals, colors, labels)):
        bx = x+28 + i*bw
        bh = int(v/mx * ch)
        rounded(d, (bx, cy+ch-bh, bx+bw-14, cy+ch), 6, c)
        d.text((bx, cy+ch+10), lb, font=font(12), fill=MUT)

def donut(d, cx, cy, r, segs, title="", box=None):
    if box:
        x, y, w, h = box
        rounded(d, (x, y, x+w, y+h), 10, CARD, CARD_LN)
        if title:
            d.text((x+16, y+12), title, font=font(15, True), fill=TXT)
    a0 = -90
    total = sum(p for _, p, _ in segs)
    for color, pct, _ in segs:
        a1 = a0 + 360 * pct / total
        d.pieslice((cx-r, cy-r, cx+r, cy+r), a0, a1, fill=color)
        a0 = a1
    d.ellipse((cx-r*0.55, cy-r*0.55, cx+r*0.55, cy+r*0.55), fill=CARD)
    # legend
    ly = cy - r - 6
    for i, (color, pct, name) in enumerate(segs):
        lx = cx + r + 24
        d.rectangle((lx, ly+i*26, lx+14, ly+i*26+14), fill=color)
        d.text((lx+22, ly+i*26-2), f"{name} ({pct})", font=font(13), fill=MUT)

def header_bar(d, title):
    d.rectangle((0, 0, W, 54), fill=(10, 14, 20))
    d.ellipse((18, 20, 30, 32), fill=AMB)
    d.text((40, 16), title, font=font(18, True), fill=TXT)
    d.text((W-150, 20), "Today", font=font(12), fill=MUT)

def status_pill(d, x, y, text, color):
    f = font(13, True)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x+tw+24, y+30), radius=15, fill=tuple(int(c*0.25) for c in color), outline=color)
    d.text((x+12, y+6), text, font=f, fill=color)

# ---------- 1: Calibration Compliance ----------
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
header_bar(d, "Calibration Compliance & Due-Date Tracking")
status_pill(d, W-460, 12, "ZERO OVERDUE — 2 CONSECUTIVE AUDITS", GREEN)
kpi_card(d, 30, 80, 265, 120, "TOTAL ASSETS", "712", "ISO/IEC 17025:2017 scope")
kpi_card(d, 315, 80, 265, 120, "DUE ≤ 30 DAYS", "38", "auto-reminders active", CYAN)
kpi_card(d, 600, 80, 265, 120, "DUE ≤ 14 DAYS", "12", "escalation to owners", AMB)
kpi_card(d, 885, 80, 285, 120, "OVERDUE", "0", "zero for 24 months", GREEN)
line_chart(d, 30, 230, 740, 300, [12, 9, 11, 7, 8, 5, 6, 4, 3, 3, 2, 0], CYAN, "Instruments pending calibration — 12-month trend")
donut(d, 985, 395, 80, [(GREEN, 92, "In cal"), (CYAN, 5, "≤30d"), (AMB, 3, "≤14d")], "Compliance status", box=(830, 230, 340, 300))
bar_chart(d, 30, 560, 1140, 110, ["Airbag", "Seatbelt", "Steer Whl", "DAQ", "Hand Tools"], [310, 180, 96, 74, 52], [CYAN, CYAN, CYAN, AMB, MUT], "Assets by lab area")
xlabels(d, 30, 540, 740, ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
im.save(f"{OUT}/dash-calibration.png")

# ---------- 2: Audit & NCAR ----------
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
header_bar(d, "Audit & NCAR Monitoring")
status_pill(d, W-390, 12, "AUDIT-READY · RAG GREEN", GREEN)
kpi_card(d, 30, 80, 265, 120, "OPEN NCs", "3", "all minor severity", GREEN)
kpi_card(d, 315, 80, 265, 120, "CAPA IN PROGRESS", "5", "on schedule", CYAN)
kpi_card(d, 600, 80, 265, 120, "NC AVG AGE", "18 days", "target < 30 days", AMB)
kpi_card(d, 885, 80, 285, 120, "REPEAT FINDINGS", "0", "documentation control", GREEN)
line_chart(d, 30, 230, 560, 300, [9, 7, 8, 5, 6, 4, 4, 3, 3, 2], CYAN, "Open NC count — rolling 10 audits")
bar_chart(d, 620, 230, 550, 300, ["Cl.6.4", "Cl.7.5", "Cl.8.4", "Cl.8.5"], [3, 2, 1, 1], [AMB, CYAN, CYAN, MUT], "NC by ISO 17025 clause")
bar_chart(d, 30, 560, 1140, 110, ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], [2,1,2,1,1,0,1,0,0,0,0,0], [CYAN]*12, "Internal audit schedule coverage — 2026")
xlabels(d, 30, 540, 560, ["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10"])
im.save(f"{OUT}/dash-audit.png")

# ---------- 3: Quality KPI ----------
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
header_bar(d, "Quality KPI / Test Result Summary")
status_pill(d, W-400, 12, "AUTO-REFRESH · 1 SOURCE", CYAN)
kpi_card(d, 30, 80, 265, 120, "FIRST-PASS YIELD", "98.6%", "+1.2 pts vs last quarter", GREEN)
kpi_card(d, 315, 80, 265, 120, "TEST TURNAROUND", "3.2 days", "-18% after automation", CYAN)
kpi_card(d, 600, 80, 265, 120, "REJECTIONS MTD", "7", "top: rig #4 sensor", AMB)
kpi_card(d, 885, 80, 285, 120, "REPORTS AUTO-GEN", "46", "mgmt review pack — minutes", CYAN)
line_chart(d, 30, 230, 740, 300, [95.1, 95.8, 96.2, 96.0, 96.9, 97.3, 97.5, 97.8, 98.1, 98.2, 98.4, 98.6], GREEN, "First-pass yield — 12-month trend (%)")
donut(d, 985, 395, 80, [(GREEN, 84, "Pass"), (AMB, 10, "Rework"), (RED, 6, "Reject")], "Test outcomes MTD (%)", box=(830, 230, 340, 300))
bar_chart(d, 30, 560, 1140, 120, ["Rig 1: 96.1%", "Rig 2: 98.0%", "Rig 3: 99.2%", "Rig 4: 94.3%", "Rig 5: 98.4%"], [96.1, 98.0, 99.2, 94.3, 98.4], [CYAN, CYAN, CYAN, AMB, CYAN], "First-pass yield by test rig (%)")
xlabels(d, 30, 540, 740, ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
im.save(f"{OUT}/dash-kpi.png")

# ---------- 4: NC Automation flow ----------
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
header_bar(d, "NC Report Automation Workflow — Power Automate")
status_pill(d, W-420, 12, "AUDIT TRAIL · ON DEMAND", CYAN)
# flow diagram
steps = [("NC intake\nform", CYAN), ("Auto log +\nNC number", CYAN), ("Owner\nrouting", AMB), ("Tiered\nescalation", AMB), ("CAPA\nclosure", GREEN)]
bx = 60
for i, (label, c) in enumerate(steps):
    x0 = bx + i*230
    rounded(d, (x0, 100, x0+190, 190), 12, CARD, c)
    d.text((x0+24, 122), label, font=font(16, True), fill=TXT)
    if i < 4:
        d.line((x0+190, 145, x0+230, 145), fill=MUT, width=3)
        d.polygon([(x0+230, 138), (x0+230, 152), (x0+240, 145)], fill=MUT)
d.text((60, 210), "Every step timestamped · mapped to ISO 17025 Cl. 8.5 / IATF 16949 Cl. 10.2 corrective action requirements", font=font(14), fill=MUT)
kpi_card(d, 60, 260, 340, 130, "CAPA CYCLE TIME", "-34%", "since flow go-live", GREEN)
kpi_card(d, 430, 260, 340, 130, "ESCALATION MISSES", "0", "tiered reminders active", GREEN)
kpi_card(d, 800, 260, 340, 130, "EVIDENCE RETRIEVAL", "< 1 min", "timestamped trail", CYAN)
line_chart(d, 60, 420, 540, 230, [28, 26, 24, 21, 19, 17, 15, 13], GREEN, "Avg CAPA closure days — trending down")
bar_chart(d, 630, 420, 510, 230, ["Intake", "Assign", "Action", "Verify", "Close"], [8, 6, 12, 9, 5], [CYAN, CYAN, AMB, AMB, GREEN], "NCs currently at each stage")
xlabels(d, 60, 660, 540, ["W1","W2","W3","W4","W5","W6","W7","W8"])
im.save(f"{OUT}/dash-ncflow.png")

print("generated:", os.listdir(OUT))
