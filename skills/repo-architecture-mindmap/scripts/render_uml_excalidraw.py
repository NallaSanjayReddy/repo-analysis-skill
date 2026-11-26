#!/usr/bin/env python3
"""
Excalidraw-Style Hand-Drawn UML & Animated Activation Diagram Renderer.
Supports:
  - UML Sequence & Activation Diagrams (Stickman, Boxes, Shield, DB Cylinder, Lifelines, Growing Activation Bars, Sync/Return Arrows)
  - UML Activity Diagrams (Start, Action States, Decision Diamonds, Guards, Animated Execution Token, End Node)
Outputs:
  - Editable .excalidraw JSON (openable directly in excalidraw.com / VS Code Excalidraw)
  - High-Res Static .png (1920x1080)
  - Animated Looping .gif (1280x720)
  - Full HD 24fps H.264 .mp4 (1920x1080, yuv420p)
"""
import argparse
import hashlib
import json
import math
import os
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import imageio.v2 as imageio
import numpy as np

FONT_DIR = r"C:\Windows\Fonts"

def load_font(names, size):
    for name in names:
        p = os.path.join(FONT_DIR, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

# Palette (Excalidraw Warm Sketchbook)
BG_SKETCH  = (252, 250, 245)
DOT_GRID   = (226, 222, 212)
INK        = (30, 30, 36)
WHITE      = (255, 255, 255)
MUTED      = (110, 118, 129)
EX_BLUE    = (25, 113, 194)
EX_BLUE_BG = (231, 245, 255)
EX_ORANGE  = (232, 89, 12)
EX_ORG_BG  = (255, 244, 230)
EX_GREEN   = (47, 158, 68)
EX_GRN_BG  = (235, 251, 238)
EX_PURPLE  = (103, 65, 217)
EX_PUR_BG  = (243, 240, 255)
EX_RED     = (224, 49, 49)

def _rng(seed_key):
    h = int(hashlib.md5(str(seed_key).encode()).hexdigest()[:8], 16)
    return random.Random(h)

def rough_line(draw, p0, p1, color=INK, width=3, roughness=1.6, seed="line", dashed=False):
    """Draw an Excalidraw-style slightly jittered double-stroke line."""
    r = _rng(seed)
    x0, y0 = p0
    x1, y1 = p1
    dist = math.hypot(x1 - x0, y1 - y0)
    if dist < 1:
        return
    if dashed:
        dash_len = 14
        gap_len = 10
        n = max(1, int(dist / (dash_len + gap_len)))
        for i in range(n):
            t0 = (i * (dash_len + gap_len)) / dist
            t1 = min(1.0, (i * (dash_len + gap_len) + dash_len) / dist)
            sx = x0 + (x1 - x0) * t0 + r.uniform(-0.8, 0.8)
            sy = y0 + (y1 - y0) * t0 + r.uniform(-0.8, 0.8)
            ex = x0 + (x1 - x0) * t1 + r.uniform(-0.8, 0.8)
            ey = y0 + (y1 - y0) * t1 + r.uniform(-0.8, 0.8)
            draw.line([(sx, sy), (ex, ey)], fill=color, width=width)
        return

    segs = max(4, int(dist / 35))
    for pass_i in range(2):
        pts = []
        for i in range(segs + 1):
            t = i / segs
            jit = roughness * (0.3 if i in (0, segs) else 1.0)
            px = x0 + (x1 - x0) * t + r.uniform(-jit, jit)
            py = y0 + (y1 - y0) * t + r.uniform(-jit, jit)
            pts.append((px, py))
        draw.line(pts, fill=color, width=max(1, width - pass_i))

def rough_rect(draw, box, fill=WHITE, outline=INK, width=3, seed="rect", radius=10):
    x0, y0, x1, y1 = box
    if fill is not None:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=fill)
    rough_line(draw, (x0 + 4, y0), (x1 - 4, y0), outline, width, 1.5, f"{seed}_t")
    rough_line(draw, (x1, y0 + 4), (x1, y1 - 4), outline, width, 1.5, f"{seed}_r")
    rough_line(draw, (x1 - 4, y1), (x0 + 4, y1), outline, width, 1.5, f"{seed}_b")
    rough_line(draw, (x0, y1 - 4), (x0, y0 + 4), outline, width, 1.5, f"{seed}_l")

def rough_arrow(draw, p0, p1, color=INK, width=3, dashed=False, progress=1.0, seed="arr"):
    x0, y0 = p0
    x1, y1 = p1
    tx = x0 + (x1 - x0) * progress
    ty = y0 + (y1 - y0) * progress
    rough_line(draw, (x0, y0), (tx, ty), color=color, width=width, roughness=1.2, seed=seed, dashed=dashed)
    if progress > 0.15:
        angle = math.atan2(ty - y0, tx - x0)
        hlen = 15
        a1 = (tx + hlen * math.cos(angle + 2.65), ty + hlen * math.sin(angle + 2.65))
        a2 = (tx + hlen * math.cos(angle - 2.65), ty + hlen * math.sin(angle - 2.65))
        draw.polygon([(tx, ty), a1, a2], fill=color)
    return (tx, ty)

def draw_stickman(draw, cx, cy, color=INK):
    draw.ellipse([cx - 13, cy - 38, cx + 13, cy - 12], fill=WHITE, outline=color, width=3)
    rough_line(draw, (cx, cy - 12), (cx, cy + 18), color, 3, 1.0, f"sm_body_{cx}")
    rough_line(draw, (cx - 20, cy - 2), (cx + 20, cy - 2), color, 3, 1.0, f"sm_arm_{cx}")
    rough_line(draw, (cx, cy + 18), (cx - 16, cy + 40), color, 3, 1.0, f"sm_l1_{cx}")
    rough_line(draw, (cx, cy + 18), (cx + 16, cy + 40), color, 3, 1.0, f"sm_l2_{cx}")

def draw_db_cylinder(draw, cx, cy, w=88, h=76, fill=EX_BLUE_BG, stroke=EX_BLUE):
    rx, ry = w // 2, 13
    yt, yb = cy - h // 2 + ry, cy + h // 2 - ry
    draw.rectangle([cx - rx, yt, cx + rx, yb], fill=fill)
    draw.pieslice([cx - rx, yb - ry, cx + rx, yb + ry], 0, 180, fill=fill)
    draw.arc([cx - rx, yb - ry, cx + rx, yb + ry], 0, 180, fill=stroke, width=3)
    rough_line(draw, (cx - rx, yt), (cx - rx, yb), stroke, 3, 1.0, f"db_l_{cx}")
    rough_line(draw, (cx + rx, yt), (cx + rx, yb), stroke, 3, 1.0, f"db_r_{cx}")
    draw.ellipse([cx - rx, yt - ry, cx + rx, yt + ry], fill=(208, 235, 255), outline=stroke, width=3)

def draw_shield(draw, cx, cy, w=74, h=76, fill=EX_ORG_BG, stroke=EX_ORANGE):
    pts = [
        (cx, cy - h // 2),
        (cx + w // 2, cy - h // 4),
        (cx + w // 2 - 4, cy + h // 6),
        (cx, cy + h // 2),
        (cx - w // 2 + 4, cy + h // 6),
        (cx - w // 2, cy - h // 4),
    ]
    draw.polygon(pts, fill=fill)
    for i in range(len(pts)):
        rough_line(draw, pts[i], pts[(i + 1) % len(pts)], stroke, 3, 1.1, f"sh_{cx}_{i}")

def draw_diamond(draw, cx, cy, w=180, h=96, fill=EX_ORG_BG, stroke=EX_ORANGE, seed="dia"):
    pts = [(cx, cy - h // 2), (cx + w // 2, cy), (cx, cy + h // 2), (cx - w // 2, cy)]
    draw.polygon(pts, fill=fill)
    for i in range(4):
        rough_line(draw, pts[i], pts[(i + 1) % 4], stroke, 3, 1.3, f"{seed}_{i}")

# ==============================================================================
# 1. UML SEQUENCE & ANIMATED ACTIVATION DIAGRAM
# ==============================================================================
def render_sequence_frame(spec, active_msg=None, msg_progress=1.0):
    W, H = 1920, 1080
    img = Image.new("RGB", (W, H), BG_SKETCH)
    draw = ImageDraw.Draw(img)

    f_title = load_font(["segoeuib.ttf", "arialbd.ttf"], 32)
    f_sub   = load_font(["consolab.ttf", "courbd.ttf"], 14)
    f_actor = load_font(["segoeuib.ttf", "arialbd.ttf"], 18)
    f_msg   = load_font(["consolab.ttf", "courbd.ttf"], 16)
    f_badge = load_font(["consolab.ttf", "courbd.ttf"], 13)

    # Sketchbook dot grid
    for x in range(24, W, 28):
        for y in range(24, H, 28):
            draw.point((x, y), fill=DOT_GRID)

    # Header
    rough_rect(draw, [48, 24, W - 48, 102], fill=WHITE, outline=INK, width=3, seed="hdr")
    draw.rectangle([48, 24, 62, 102], fill=EX_ORANGE)
    draw.text((80, 34), f"UML SEQUENCE & ACTIVATION DIAGRAM  |  {spec['title']}", font=f_title, fill=INK)
    draw.text((80, 74), f"EXCALIDRAW SKETCH ENGINE  |  {spec.get('subtitle', '')}", font=f_sub, fill=EX_BLUE)

    actors = spec["actors"]
    messages = spec["messages"]
    n_act = len(actors)
    margin_x = 180
    span_x = (W - 2 * margin_x) // max(1, n_act - 1)
    actor_x = {a["id"]: margin_x + i * span_x for i, a in enumerate(actors)}

    lifeline_top = 248
    lifeline_bot = H - 72
    step_y = (lifeline_bot - lifeline_top - 60) // max(1, len(messages))

    # Draw Lifelines
    for a in actors:
        ax = actor_x[a["id"]]
        rough_line(draw, (ax, lifeline_top), (ax, lifeline_bot), color=(156, 163, 175), width=2, dashed=True, seed=f"ll_{a['id']}")

    # Compute Activation Bars per Actor based on active_msg
    # Each message activates its target until a return message leaves that target (or end of flow)
    max_visible = len(messages) - 1 if active_msg is None else active_msg
    activations = {}  # actor_id -> list of (y_start, y_end, is_hot)
    open_act = {}     # actor_id -> y_start

    # User actor is active from message 0
    if max_visible >= 0 and messages:
        first_src = messages[0]["from"]
        open_act[first_src] = lifeline_top + 20

    for idx in range(max_visible + 1):
        m = messages[idx]
        y_m = lifeline_top + 38 + idx * step_y
        cur_p = msg_progress if (active_msg is not None and idx == active_msg) else 1.0
        if m.get("type") == "return":
            src = m["from"]
            if src in open_act:
                y_s = open_act.pop(src)
                y_e = y_s + (y_m - y_s) * cur_p if (active_msg == idx) else y_m + 10
                activations.setdefault(src, []).append((y_s, y_e, active_msg == idx))
        else:
            tgt = m["to"]
            if tgt not in open_act and cur_p > 0.7:
                open_act[tgt] = y_m - 6

    # Close any still-open activation bars down to current message y
    cur_y_front = lifeline_top + 38 + max_visible * step_y + 24 if max_visible >= 0 else lifeline_top + 30
    for aid, y_s in open_act.items():
        y_e = max(y_s + 24, cur_y_front)
        is_hot = (active_msg is not None and (messages[active_msg]["to"] == aid or messages[active_msg]["from"] == aid))
        activations.setdefault(aid, []).append((y_s, y_e, is_hot))

    # Draw Activation Bars on Lifelines
    for aid, bars in activations.items():
        ax = actor_x[aid]
        for b_i, (ys, ye, hot) in enumerate(bars):
            b_fill = EX_ORG_BG if hot else EX_BLUE_BG
            b_out  = EX_ORANGE if hot else EX_BLUE
            rough_rect(draw, [ax - 12, int(ys), ax + 12, int(ye)], fill=b_fill, outline=b_out, width=3, seed=f"act_{aid}_{b_i}", radius=4)

    # Draw Actor Headers (Stickman, DB Cylinder, Shield, or Service Box)
    for a in actors:
        ax = actor_x[a["id"]]
        kind = a.get("kind", "service")
        is_actor_hot = (active_msg is not None and (messages[active_msg]["from"] == a["id"] or messages[active_msg]["to"] == a["id"]))
        col = EX_ORANGE if is_actor_hot else EX_BLUE
        if kind == "user":
            draw_stickman(draw, ax, 166, color=EX_ORANGE if is_actor_hot else INK)
        elif kind == "database":
            draw_db_cylinder(draw, ax, 168, stroke=col)
        elif kind == "shield":
            draw_shield(draw, ax, 168, stroke=EX_ORANGE)
        else:
            rough_rect(draw, [ax - 94, 132, ax + 94, 202], fill=EX_ORG_BG if is_actor_hot else WHITE, outline=col, width=3, seed=f"box_{a['id']}")
            in_lbl = a.get("badge", "<<service>>")
            iw = draw.textlength(in_lbl, font=f_badge)
            draw.text((ax - iw / 2, 158), in_lbl, font=f_badge, fill=col)
        lbl_w = draw.textlength(a["label"], font=f_actor)
        draw.text((ax - lbl_w / 2, 214), a["label"], font=f_actor, fill=INK)

    # Draw Messages & Animated Request Arrows
    for idx in range(max_visible + 1):
        m = messages[idx]
        y_m = lifeline_top + 38 + idx * step_y
        x_from = actor_x[m["from"]]
        x_to   = actor_x[m["to"]]
        offset_from = 14 if x_to > x_from else -14
        offset_to   = -14 if x_to > x_from else 14
        p0 = (x_from + offset_from, y_m)
        p1 = (x_to + offset_to, y_m)

        is_curr = (active_msg is not None and idx == active_msg)
        cur_p = msg_progress if is_curr else 1.0
        is_ret = (m.get("type") == "return")
        m_col = EX_ORANGE if is_curr else (EX_GREEN if is_ret else EX_BLUE)

        tip = rough_arrow(draw, p0, p1, color=m_col, width=4 if is_curr else 3, dashed=is_ret, progress=cur_p, seed=f"msg_{idx}")

        # Glowing pulse packet on active arrow
        if is_curr and cur_p < 0.98:
            draw.ellipse([tip[0] - 10, tip[1] - 10, tip[0] + 10, tip[1] + 10], fill=EX_ORANGE, outline=INK, width=2)

        # Label pill centered above arrow
        lbl = f"{idx + 1}. {m['label']}"
        lw = int(draw.textlength(lbl, font=f_msg)) + 16
        mx = (x_from + x_to) / 2
        draw.rectangle([mx - lw / 2, y_m - 30, mx + lw / 2, y_m - 6], fill=EX_ORG_BG if is_curr else WHITE, outline=m_col, width=1)
        draw.text((mx - lw / 2 + 8, y_m - 27), lbl, font=f_msg, fill=INK)

    # Footer
    draw.text((48, H - 34), "EXCALIDRAW-STYLE UML ACTIVATION ENGINE  |  EXPORTS .EXCALIDRAW + .PNG + .GIF + .MP4", font=f_badge, fill=MUTED)
    return img


# ==============================================================================
# 2. UML ACTIVITY DIAGRAM (WITH ANIMATED EXECUTION TOKEN)
# ==============================================================================
def render_activity_frame(spec, active_step=None, edge_progress=1.0):
    W, H = 1920, 1080
    img = Image.new("RGB", (W, H), BG_SKETCH)
    draw = ImageDraw.Draw(img)

    f_title = load_font(["segoeuib.ttf", "arialbd.ttf"], 32)
    f_sub   = load_font(["consolab.ttf", "courbd.ttf"], 14)
    f_node  = load_font(["segoeuib.ttf", "arialbd.ttf"], 18)
    f_guard = load_font(["consolab.ttf", "courbd.ttf"], 14)
    f_badge = load_font(["consolab.ttf", "courbd.ttf"], 13)

    for x in range(24, W, 28):
        for y in range(24, H, 28):
            draw.point((x, y), fill=DOT_GRID)

    rough_rect(draw, [48, 24, W - 48, 102], fill=WHITE, outline=INK, width=3, seed="ahdr")
    draw.rectangle([48, 24, 62, 102], fill=EX_PURPLE)
    draw.text((80, 34), f"UML ACTIVITY DIAGRAM  |  {spec['title']}", font=f_title, fill=INK)
    draw.text((80, 74), f"EXCALIDRAW SKETCH ENGINE  |  {spec.get('subtitle', '')}", font=f_sub, fill=EX_PURPLE)

    nodes = {n["id"]: n for n in spec["nodes"]}
    edges = spec["edges"]
    max_e = len(edges) - 1 if active_step is None else active_step

    # Draw Edges
    for idx, e in enumerate(edges):
        n0 = nodes[e["from"]]
        n1 = nodes[e["to"]]
        p0 = (n0["x"], n0["y"])
        p1 = (n1["x"], n1["y"])
        # Shorten endpoints to stop at node borders
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        rx0 = 28 if n0.get("kind") in ("start","end") else 118; ry0 = 28 if n0.get("kind") in ("start","end") else 52; sp0 = (p0[0] + math.cos(ang) * rx0, p0[1] + math.sin(ang) * ry0)
        rx1 = 30 if n1.get("kind") in ("start","end") else 120; ry1 = 30 if n1.get("kind") in ("start","end") else 56; sp1 = (p1[0] - math.cos(ang) * rx1, p1[1] - math.sin(ang) * ry1)

        if active_step is not None and idx > active_step:
            rough_line(draw, sp0, sp1, color=(205, 210, 218), width=2, dashed=True, seed=f"ae_{idx}")
            continue

        is_curr = (active_step is not None and idx == active_step)
        cur_p = edge_progress if is_curr else 1.0
        ecol = EX_ORANGE if is_curr else EX_BLUE
        tip = rough_arrow(draw, sp0, sp1, color=ecol, width=4 if is_curr else 3, progress=cur_p, seed=f"ae_{idx}")
        if is_curr and cur_p < 0.98:
            draw.ellipse([tip[0] - 11, tip[1] - 11, tip[0] + 11, tip[1] + 11], fill=EX_ORANGE, outline=INK, width=2)
        if e.get("guard"):
            mx, my = (sp0[0] + sp1[0]) / 2, (sp0[1] + sp1[1]) / 2
            gw = int(draw.textlength(e["guard"], font=f_guard)) + 14
            draw.rectangle([mx - gw / 2, my - 14, mx + gw / 2, my + 12], fill=WHITE, outline=ecol, width=1)
            draw.text((mx - gw / 2 + 7, my - 10), e["guard"], font=f_guard, fill=ecol)

    # Draw Nodes
    active_node_id = edges[active_step]["to"] if (active_step is not None and active_step < len(edges) and edge_progress >= 0.85) else (edges[active_step]["from"] if active_step is not None and active_step < len(edges) else None)
    for n in spec["nodes"]:
        nx, ny = n["x"], n["y"]
        kind = n.get("kind", "action")
        hot = (active_node_id == n["id"])
        if kind == "start":
            draw.ellipse([nx - 24, ny - 24, nx + 24, ny + 24], fill=EX_ORANGE if hot else INK)
        elif kind == "end":
            draw.ellipse([nx - 26, ny - 26, nx + 26, ny + 26], fill=WHITE, outline=EX_GREEN if hot else INK, width=4)
            draw.ellipse([nx - 15, ny - 15, nx + 15, ny + 15], fill=EX_GREEN if hot else INK)
        elif kind == "decision":
            draw_diamond(draw, nx, ny, 210, 110, fill=EX_ORG_BG if hot else (255, 249, 219), stroke=EX_ORANGE if hot else (217, 119, 6), seed=n["id"])
            tw = draw.textlength(n["label"], font=f_node)
            draw.text((nx - tw / 2, ny - 10), n["label"], font=f_node, fill=INK)
        else:
            rough_rect(draw, [nx - 115, ny - 42, nx + 115, ny + 42], fill=EX_ORG_BG if hot else EX_BLUE_BG, outline=EX_ORANGE if hot else EX_BLUE, width=4 if hot else 3, seed=n["id"], radius=18)
            tw = draw.textlength(n["label"], font=f_node)
            draw.text((nx - tw / 2, ny - 10), n["label"], font=f_node, fill=INK)

    draw.text((48, H - 34), "EXCALIDRAW-STYLE UML ACTIVITY ENGINE  |  EXPORTS .EXCALIDRAW + .PNG + .GIF + .MP4", font=f_badge, fill=MUTED)
    return img



# ==============================================================================
# 3. UML CLASS DIAGRAM (3-COMPARTMENT BOXES + INHERITANCE / COMPOSITION)
# ==============================================================================
def render_class_frame(spec, active_step=None, progress=1.0):
    W, H = 1920, 1080
    img = Image.new("RGB", (W, H), BG_SKETCH)
    draw = ImageDraw.Draw(img)

    f_title = load_font(["segoeuib.ttf", "arialbd.ttf"], 32)
    f_sub   = load_font(["consolab.ttf", "courbd.ttf"], 14)
    f_cname = load_font(["segoeuib.ttf", "arialbd.ttf"], 19)
    f_ster  = load_font(["consolab.ttf", "courbd.ttf"], 13)
    f_mem   = load_font(["consola.ttf", "cour.ttf"], 14)
    f_rel   = load_font(["consolab.ttf", "courbd.ttf"], 13)

    for x in range(24, W, 28):
        for y in range(24, H, 28):
            draw.point((x, y), fill=DOT_GRID)

    rough_rect(draw, [48, 24, W - 48, 102], fill=WHITE, outline=INK, width=3, seed="chdr")
    draw.rectangle([48, 24, 62, 102], fill=EX_GREEN)
    draw.text((80, 34), f"UML CLASS DIAGRAM  |  {spec['title']}", font=f_title, fill=INK)
    draw.text((80, 74), f"EXCALIDRAW SKETCH ENGINE  |  {spec.get('subtitle', '')}", font=f_sub, fill=EX_GREEN)

    classes = {c["id"]: c for c in spec["classes"]}
    rels = spec["relations"]

    # Draw Relations
    for idx, r in enumerate(rels):
        c0 = classes[r["from"]]
        c1 = classes[r["to"]]
        p0, p1 = (c0["x"], c0["y"]), (c1["x"], c1["y"])
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        sp0 = (p0[0] + math.cos(ang) * 165, p0[1] + math.sin(ang) * 95)
        sp1 = (p1[0] - math.cos(ang) * 165, p1[1] - math.sin(ang) * 95)

        if active_step is not None and idx > active_step:
            rough_line(draw, sp0, sp1, color=(205, 210, 218), width=2, dashed=True, seed=f"cr_{idx}")
            continue

        is_curr = (active_step is not None and idx == active_step)
        cur_p = progress if is_curr else 1.0
        rcol = EX_ORANGE if is_curr else EX_BLUE
        kind = r.get("kind", "association")
        tip = rough_arrow(draw, sp0, sp1, color=rcol, width=4 if is_curr else 3, dashed=(kind == "dependency"), progress=cur_p, seed=f"cr_{idx}")

        # Draw UML inheritance hollow triangle or composition diamond
        if cur_p > 0.85:
            if kind == "inheritance":
                hlen = 18
                a1 = (sp1[0] + hlen * math.cos(ang + 2.6), sp1[1] + hlen * math.sin(ang + 2.6))
                a2 = (sp1[0] + hlen * math.cos(ang - 2.6), sp1[1] + hlen * math.sin(ang - 2.6))
                draw.polygon([sp1, a1, a2], fill=WHITE, outline=rcol)
            elif kind == "composition":
                d = 12
                pts = [
                    sp0,
                    (sp0[0] + d * math.cos(ang + 0.5), sp0[1] + d * math.sin(ang + 0.5)),
                    (sp0[0] + 2 * d * math.cos(ang), sp0[1] + 2 * d * math.sin(ang)),
                    (sp0[0] + d * math.cos(ang - 0.5), sp0[1] + d * math.sin(ang - 0.5)),
                ]
                draw.polygon(pts, fill=rcol, outline=INK)

        if r.get("label"):
            mx, my = (sp0[0] + sp1[0]) / 2, (sp0[1] + sp1[1]) / 2
            lw = int(draw.textlength(r["label"], font=f_rel)) + 14
            draw.rectangle([mx - lw / 2, my - 13, mx + lw / 2, my + 11], fill=WHITE, outline=rcol, width=1)
            draw.text((mx - lw / 2 + 7, my - 9), r["label"], font=f_rel, fill=rcol)

    # Draw 3-Compartment UML Class Boxes
    hot_ids = set()
    if active_step is not None and active_step < len(rels):
        hot_ids.add(rels[active_step]["from"])
        if progress >= 0.8:
            hot_ids.add(rels[active_step]["to"])

    for c in spec["classes"]:
        cx, cy = c["x"], c["y"]
        w = c.get("w", 320)
        attrs = c.get("attributes", [])
        meths = c.get("methods", [])
        h_hdr = 56 if c.get("stereotype") else 40
        h_att = max(28, len(attrs) * 22 + 12)
        h_met = max(28, len(meths) * 22 + 12)
        tot_h = h_hdr + h_att + h_met
        x0, y0 = cx - w // 2, cy - tot_h // 2
        x1, y1 = x0 + w, y0 + tot_h

        hot = c["id"] in hot_ids
        out_col = EX_ORANGE if hot else EX_GREEN
        bg_hdr = EX_ORG_BG if hot else EX_GRN_BG

        rough_rect(draw, [x0, y0, x1, y1], fill=WHITE, outline=out_col, width=4 if hot else 3, seed=c["id"], radius=6)
        draw.rectangle([x0 + 2, y0 + 2, x1 - 2, y0 + h_hdr], fill=bg_hdr)
        rough_line(draw, (x0, y0 + h_hdr), (x1, y0 + h_hdr), out_col, 2, 1.0, f"{c['id']}_h1")
        rough_line(draw, (x0, y0 + h_hdr + h_att), (x1, y0 + h_hdr + h_att), out_col, 2, 1.0, f"{c['id']}_h2")

        if c.get("stereotype"):
            sw = draw.textlength(c["stereotype"], font=f_ster)
            draw.text((cx - sw / 2, y0 + 7), c["stereotype"], font=f_ster, fill=out_col)
            nw = draw.textlength(c["name"], font=f_cname)
            draw.text((cx - nw / 2, y0 + 26), c["name"], font=f_cname, fill=INK)
        else:
            nw = draw.textlength(c["name"], font=f_cname)
            draw.text((cx - nw / 2, y0 + 10), c["name"], font=f_cname, fill=INK)

        ay = y0 + h_hdr + 6
        for a in attrs:
            draw.text((x0 + 14, ay), a, font=f_mem, fill=INK)
            ay += 22
        my = y0 + h_hdr + h_att + 6
        for m in meths:
            draw.text((x0 + 14, my), m, font=f_mem, fill=EX_BLUE)
            my += 22

    draw.text((48, H - 34), "EXCALIDRAW-STYLE UML CLASS ENGINE  |  EXPORTS .EXCALIDRAW + .PNG + .GIF + .MP4", font=f_rel, fill=MUTED)
    return img


# ==============================================================================
# 4. UML STATE TRANSITION DIAGRAM (FINITE STATE MACHINE)
# ==============================================================================
def render_state_frame(spec, active_step=None, progress=1.0):
    W, H = 1920, 1080
    img = Image.new("RGB", (W, H), BG_SKETCH)
    draw = ImageDraw.Draw(img)

    f_title = load_font(["segoeuib.ttf", "arialbd.ttf"], 32)
    f_sub   = load_font(["consolab.ttf", "courbd.ttf"], 14)
    f_sname = load_font(["segoeuib.ttf", "arialbd.ttf"], 20)
    f_sact  = load_font(["consola.ttf", "cour.ttf"], 13)
    f_tr    = load_font(["consolab.ttf", "courbd.ttf"], 14)

    for x in range(24, W, 28):
        for y in range(24, H, 28):
            draw.point((x, y), fill=DOT_GRID)

    rough_rect(draw, [48, 24, W - 48, 102], fill=WHITE, outline=INK, width=3, seed="shdr")
    draw.rectangle([48, 24, 62, 102], fill=EX_BLUE)
    draw.text((80, 34), f"UML STATE TRANSITION DIAGRAM  |  {spec['title']}", font=f_title, fill=INK)
    draw.text((80, 74), f"EXCALIDRAW SKETCH ENGINE  |  {spec.get('subtitle', '')}", font=f_sub, fill=EX_BLUE)

    states = {s["id"]: s for s in spec["states"]}
    trans = spec["transitions"]

    for idx, tr in enumerate(trans):
        s0, s1 = states[tr["from"]], states[tr["to"]]
        p0, p1 = (s0["x"], s0["y"]), (s1["x"], s1["y"])
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        rx0 = 26 if s0.get("kind") in ("initial", "final") else 128
        ry0 = 26 if s0.get("kind") in ("initial", "final") else 56
        rx1 = 28 if s1.get("kind") in ("initial", "final") else 130
        ry1 = 28 if s1.get("kind") in ("initial", "final") else 58
        sp0 = (p0[0] + math.cos(ang) * rx0, p0[1] + math.sin(ang) * ry0)
        sp1 = (p1[0] - math.cos(ang) * rx1, p1[1] - math.sin(ang) * ry1)

        if active_step is not None and idx > active_step:
            rough_line(draw, sp0, sp1, color=(205, 210, 218), width=2, dashed=True, seed=f"st_{idx}")
            continue

        is_curr = (active_step is not None and idx == active_step)
        cur_p = progress if is_curr else 1.0
        tcol = EX_ORANGE if is_curr else EX_PURPLE
        tip = rough_arrow(draw, sp0, sp1, color=tcol, width=4 if is_curr else 3, progress=cur_p, seed=f"st_{idx}")
        if is_curr and cur_p < 0.98:
            draw.ellipse([tip[0] - 10, tip[1] - 10, tip[0] + 10, tip[1] + 10], fill=EX_ORANGE, outline=INK, width=2)
        if tr.get("label"):
            mx, my = (sp0[0] + sp1[0]) / 2, (sp0[1] + sp1[1]) / 2 - 14
            lw = int(draw.textlength(tr["label"], font=f_tr)) + 16
            draw.rectangle([mx - lw / 2, my - 12, mx + lw / 2, my + 12], fill=EX_ORG_BG if is_curr else WHITE, outline=tcol, width=1)
            draw.text((mx - lw / 2 + 8, my - 9), tr["label"], font=f_tr, fill=INK)

    active_state = trans[active_step]["to"] if (active_step is not None and active_step < len(trans) and progress >= 0.85) else (trans[active_step]["from"] if active_step is not None and active_step < len(trans) else None)
    for s in spec["states"]:
        sx, sy = s["x"], s["y"]
        kind = s.get("kind", "state")
        hot = (active_state == s["id"])
        if kind == "initial":
            draw.ellipse([sx - 22, sy - 22, sx + 22, sy + 22], fill=EX_ORANGE if hot else INK)
        elif kind == "final":
            draw.ellipse([sx - 26, sy - 26, sx + 26, sy + 26], fill=WHITE, outline=EX_GREEN if hot else INK, width=4)
            draw.ellipse([sx - 15, sy - 15, sx + 15, sy + 15], fill=EX_GREEN if hot else INK)
        else:
            rough_rect(draw, [sx - 125, sy - 54, sx + 125, sy + 54], fill=EX_ORG_BG if hot else EX_PUR_BG, outline=EX_ORANGE if hot else EX_PURPLE, width=4 if hot else 3, seed=s["id"], radius=22)
            tw = draw.textlength(s["label"], font=f_sname)
            draw.text((sx - tw / 2, sy - 42), s["label"], font=f_sname, fill=INK)
            rough_line(draw, (sx - 120, sy - 12), (sx + 120, sy - 12), EX_ORANGE if hot else EX_PURPLE, 2, 0.8, f"{s['id']}_d")
            ay = sy - 2
            for act in s.get("actions", [])[:2]:
                draw.text((sx - 110, ay), act, font=f_sact, fill=MUTED)
                ay += 22

    draw.text((48, H - 34), "EXCALIDRAW-STYLE UML STATE MACHINE ENGINE  |  EXPORTS .EXCALIDRAW + .PNG + .GIF + .MP4", font=f_tr, fill=MUTED)
    return img


# ==============================================================================
# 5. ENTITY-RELATIONSHIP DIAGRAM (ERD DATABASE SCHEMA)
# ==============================================================================
def render_erd_frame(spec, active_step=None, progress=1.0):
    W, H = 1920, 1080
    img = Image.new("RGB", (W, H), BG_SKETCH)
    draw = ImageDraw.Draw(img)

    f_title = load_font(["segoeuib.ttf", "arialbd.ttf"], 32)
    f_sub   = load_font(["consolab.ttf", "courbd.ttf"], 14)
    f_tname = load_font(["consolab.ttf", "courbd.ttf"], 18)
    f_col   = load_font(["consola.ttf", "cour.ttf"], 14)
    f_card  = load_font(["consolab.ttf", "courbd.ttf"], 14)

    for x in range(24, W, 28):
        for y in range(24, H, 28):
            draw.point((x, y), fill=DOT_GRID)

    rough_rect(draw, [48, 24, W - 48, 102], fill=WHITE, outline=INK, width=3, seed="ehdr")
    draw.rectangle([48, 24, 62, 102], fill=EX_BLUE)
    draw.text((80, 34), f"ENTITY-RELATIONSHIP DIAGRAM (ERD)  |  {spec['title']}", font=f_title, fill=INK)
    draw.text((80, 74), f"EXCALIDRAW SKETCH ENGINE  |  {spec.get('subtitle', '')}", font=f_sub, fill=EX_BLUE)

    entities = {e["id"]: e for e in spec["entities"]}
    rels = spec["relations"]

    for idx, r in enumerate(rels):
        e0, e1 = entities[r["from"]], entities[r["to"]]
        p0, p1 = (e0["x"], e0["y"]), (e1["x"], e1["y"])
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        sp0 = (p0[0] + math.cos(ang) * 168, p0[1] + math.sin(ang) * 90)
        sp1 = (p1[0] - math.cos(ang) * 168, p1[1] - math.sin(ang) * 90)

        if active_step is not None and idx > active_step:
            rough_line(draw, sp0, sp1, color=(205, 210, 218), width=2, dashed=True, seed=f"er_{idx}")
            continue

        is_curr = (active_step is not None and idx == active_step)
        cur_p = progress if is_curr else 1.0
        ecol = EX_ORANGE if is_curr else EX_BLUE
        rough_arrow(draw, sp0, sp1, color=ecol, width=4 if is_curr else 3, progress=cur_p, seed=f"er_{idx}")
        mx, my = (sp0[0] + sp1[0]) / 2, (sp0[1] + sp1[1]) / 2
        lbl = f"{r.get('cardinality', '1:N')} {r.get('label', '')}".strip()
        lw = int(draw.textlength(lbl, font=f_card)) + 16
        draw.rectangle([mx - lw / 2, my - 13, mx + lw / 2, my + 12], fill=EX_ORG_BG if is_curr else WHITE, outline=ecol, width=1)
        draw.text((mx - lw / 2 + 8, my - 9), lbl, font=f_card, fill=ecol)

    hot_ids = set()
    if active_step is not None and active_step < len(rels):
        hot_ids.add(rels[active_step]["from"])
        if progress >= 0.8:
            hot_ids.add(rels[active_step]["to"])

    for e in spec["entities"]:
        ex, ey = e["x"], e["y"]
        w = 330
        cols = e.get("columns", [])
        tot_h = 44 + len(cols) * 24 + 12
        x0, y0 = ex - w // 2, ey - tot_h // 2
        x1, y1 = x0 + w, y0 + tot_h
        hot = e["id"] in hot_ids
        out_c = EX_ORANGE if hot else EX_BLUE
        rough_rect(draw, [x0, y0, x1, y1], fill=WHITE, outline=out_c, width=4 if hot else 3, seed=e["id"], radius=8)
        draw.rectangle([x0 + 2, y0 + 2, x1 - 2, y0 + 42], fill=EX_ORG_BG if hot else EX_BLUE_BG)
        rough_line(draw, (x0, y0 + 42), (x1, y0 + 42), out_c, 2, 0.9, f"{e['id']}_h")
        draw.text((x0 + 14, y0 + 11), e["name"], font=f_tname, fill=INK)
        cy_col = y0 + 50
        for col in cols:
            c_txt = col
            c_fg = EX_ORANGE if col.startswith("PK") else (EX_PURPLE if col.startswith("FK") else INK)
            draw.text((x0 + 14, cy_col), c_txt, font=f_col, fill=c_fg)
            cy_col += 24

    draw.text((48, H - 34), "EXCALIDRAW-STYLE ERD SCHEMA ENGINE  |  EXPORTS .EXCALIDRAW + .PNG + .GIF + .MP4", font=f_card, fill=MUTED)
    return img

# ==============================================================================
# 6. NATIVE EDITABLE .EXCALIDRAW JSON EXPORTER
# ==============================================================================
def export_excalidraw_json(spec, out_path: Path):
    elements = []
    eid = 1

    def add_rect(x, y, w, h, label, stroke="#1971c2", bg="#e7f5ff"):
        nonlocal eid
        rid = f"el_{eid}"; eid += 1
        tid = f"el_{eid}"; eid += 1
        elements.append({
            "id": rid, "type": "rectangle", "x": x, "y": y, "width": w, "height": h,
            "strokeColor": stroke, "backgroundColor": bg, "fillStyle": "hachure",
            "strokeWidth": 2, "roughness": 1, "opacity": 100, "roundness": {"type": 3},
            "boundElements": [{"id": tid, "type": "text"}]
        })
        elements.append({
            "id": tid, "type": "text", "x": x + 12, "y": y + h / 2 - 10, "width": w - 24, "height": 24,
            "text": label, "fontSize": 18, "fontFamily": 1, "textAlign": "center", "verticalAlign": "middle",
            "containerId": rid, "strokeColor": "#1e1e24"
        })

    def add_arrow(x0, y0, x1, y1, stroke="#e8590c", dashed=False):
        nonlocal eid
        aid = f"el_{eid}"; eid += 1
        elements.append({
            "id": aid, "type": "arrow", "x": x0, "y": y0, "width": abs(x1 - x0), "height": abs(y1 - y0),
            "points": [[0, 0], [x1 - x0, y1 - y0]], "strokeColor": stroke, "strokeWidth": 2,
            "strokeStyle": "dashed" if dashed else "solid", "roughness": 1, "endArrowhead": "arrow"
        })

    if spec["diagram_type"] == "sequence":
        actors = spec["actors"]
        actor_x = {a["id"]: 140 + i * 260 for i, a in enumerate(actors)}
        for a in actors:
            ax = actor_x[a["id"]]
            add_rect(ax - 80, 60, 160, 60, a["label"])
            add_arrow(ax, 120, ax, 680, stroke="#868e96", dashed=True)
        for idx, m in enumerate(spec["messages"]):
            ym = 170 + idx * 70
            add_arrow(actor_x[m["from"]], ym, actor_x[m["to"]], ym, stroke="#2f9e44" if m.get("type") == "return" else "#e8590c", dashed=(m.get("type") == "return"))
    elif spec["diagram_type"] == "activity":
        nodes = {n["id"]: n for n in spec["nodes"]}
        for n in spec["nodes"]:
            add_rect(n["x"] * 0.65 - 90, n["y"] * 0.65 - 30, 180, 60, n["label"])
        for e in spec["edges"]:
            n0, n1 = nodes[e["from"]], nodes[e["to"]]
            add_arrow(n0["x"] * 0.65, n0["y"] * 0.65, n1["x"] * 0.65, n1["y"] * 0.65)
    elif spec["diagram_type"] == "class":
        cls = {c["id"]: c for c in spec["classes"]}
        for c in spec["classes"]:
            add_rect(c["x"] * 0.65 - 100, c["y"] * 0.65 - 45, 200, 90, c["name"], stroke="#2f9e44", bg="#ebfbee")
        for r in spec["relations"]:
            c0, c1 = cls[r["from"]], cls[r["to"]]
            add_arrow(c0["x"] * 0.65, c0["y"] * 0.65, c1["x"] * 0.65, c1["y"] * 0.65)
    elif spec["diagram_type"] == "state":
        sts = {s["id"]: s for s in spec["states"]}
        for s in spec["states"]:
            add_rect(s["x"] * 0.65 - 85, s["y"] * 0.65 - 35, 170, 70, s["label"], stroke="#6741d9", bg="#f3f0ff")
        for t in spec["transitions"]:
            s0, s1 = sts[t["from"]], sts[t["to"]]
            add_arrow(s0["x"] * 0.65, s0["y"] * 0.65, s1["x"] * 0.65, s1["y"] * 0.65)
    elif spec["diagram_type"] == "erd":
        ents = {e["id"]: e for e in spec["entities"]}
        for e in spec["entities"]:
            add_rect(e["x"] * 0.65 - 105, e["y"] * 0.65 - 45, 210, 90, e["name"], stroke="#1971c2", bg="#e7f5ff")
        for r in spec["relations"]:
            e0, e1 = ents[r["from"]], ents[r["to"]]
            add_arrow(e0["x"] * 0.65, e0["y"] * 0.65, e1["x"] * 0.65, e1["y"] * 0.65)

    doc = {
        "type": "excalidraw",
        "version": 2,
        "source": "repo-architecture-mindmap-skill",
        "elements": elements,
        "appState": {"viewBackgroundColor": "#fcfaf5", "gridSize": 20},
        "files": {}
    }
    out_path.write_text(json.dumps(doc, indent=2), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Render Excalidraw-style animated UML Sequence/Activation & Activity diagrams.")
    parser.add_argument("--spec", required=True, help="Path to UML JSON spec")
    parser.add_argument("--output", required=True, help="Output directory")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    out_dir = Path(args.output).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    dtype = spec["diagram_type"]
    dispatch = {
        "sequence": (render_sequence_frame, lambda s: len(s["messages"])),
        "activity": (render_activity_frame, lambda s: len(s["edges"])),
        "class":    (render_class_frame,    lambda s: len(s["relations"])),
        "state":    (render_state_frame,    lambda s: len(s["transitions"])),
        "erd":      (render_erd_frame,      lambda s: len(s["relations"])),
    }
    if dtype not in dispatch:
        raise ValueError(f"Unsupported diagram_type: {dtype}. Choose from: {list(dispatch.keys())}")
    render_fn, step_fn = dispatch[dtype]
    n_steps = step_fn(spec)

    # 1. Editable .excalidraw JSON
    ex_path = out_dir / f"uml_{dtype}.excalidraw"
    export_excalidraw_json(spec, ex_path)

    # 2. High-Res Static PNG (1920x1080)
    static_img = render_fn(spec, None, 1.0)
    png_path = out_dir / f"uml_{dtype}.png"
    static_img.save(png_path, "PNG", optimize=True)

    # 3. Animated Looping GIF (1280x720)
    gif_frames = []
    for s in range(n_steps):
        f1 = render_fn(spec, s, 0.55).resize((1280, 720), Image.Resampling.LANCZOS)
        f2 = render_fn(spec, s, 1.0).resize((1280, 720), Image.Resampling.LANCZOS)
        gif_frames.extend([f1, f2])
    f_end = static_img.resize((1280, 720), Image.Resampling.LANCZOS)
    gif_frames.extend([f_end, f_end])

    gif_path = out_dir / f"uml_{dtype}.gif"
    gif_frames[0].save(gif_path, save_all=True, append_images=gif_frames[1:], duration=600, loop=0, optimize=True)

    # 4. Full HD 24fps H.264 MP4
    mp4_path = out_dir / f"uml_{dtype}.mp4"
    writer = imageio.get_writer(str(mp4_path), fps=24, codec="libx264", quality=8, pixelformat="yuv420p", macro_block_size=None)
    try:
        for s in range(n_steps):
            for p in (0.25, 0.5, 0.75, 1.0):
                arr = np.asarray(render_fn(spec, s, p))
                reps = 2 if p < 1.0 else 9
                for _ in range(reps):
                    writer.append_data(arr)
        end_arr = np.asarray(static_img)
        for _ in range(36):
            writer.append_data(end_arr)
    finally:
        writer.close()

    print(f"SUCCESS [{dtype}]: .excalidraw ({ex_path.stat().st_size:,} B), PNG ({png_path.stat().st_size:,} B), GIF ({gif_path.stat().st_size:,} B), MP4 ({mp4_path.stat().st_size:,} B)")

if __name__ == "__main__":
    main()