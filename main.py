#!/usr/bin/env python3
"""Milo, the cutest puppy - drawn entirely with code (Python stdlib only).

One 1024x1024 PNG of a golden puppy is written to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR). No network, no extra files, no non-stdlib
imports. The PNG encoder is hand-written on top of zlib.

Scene: "Milo in the gift box". A golden puppy named Milo pops out of a
cardboard box with a little red heart on it, tongue out, big glossy
eyes looking straight at the viewer, floppy ears, tiny front paws
draped over the rim of the box.
"""

import math
import os
import struct
import zlib

W = 1024
H = 1024

# --- palette ---------------------------------------------------------------
GOLD = (233, 186, 108)
GOLD_DARK = (198, 141, 60)
GOLD_LIGHT = (247, 216, 152)
CREAM = (251, 239, 215)
FUR_SHADOW = (214, 164, 88)
BROWN = (46, 28, 16)
BROWN_SOFT = (107, 66, 38)
NOSE = (36, 22, 16)
PINK = (244, 164, 164)
TONGUE = (240, 130, 140)
WHITE = (255, 255, 255)


def _clamp01(v):
    if v < 0.0:
        return 0.0
    if v > 1.0:
        return 1.0
    return v


def _lerp(a, b, t):
    return int(a + (b - a) * t + 0.5)


class Canvas:
    """A plain RGB canvas with a fur mask for the speckle pass."""

    def __init__(self):
        self.pix = bytearray(W * H * 3)
        self.mask = bytearray(W * H)

    # -- low level ------------------------------------------------------
    def _blend_px(self, x, y, r, g, b, a):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            p = self.pix
            p[i] = int(p[i] + (r - p[i]) * a)
            p[i + 1] = int(p[i + 1] + (g - p[i + 1]) * a)
            p[i + 2] = int(p[i + 2] + (b - p[i + 2]) * a)

    def _fill_span(self, y, x0, x1, r, g, b, alpha, mark):
        """Fill integer pixel span [x0, x1] on row y (clipped)."""
        if y < 0 or y >= H:
            return
        if x0 < 0:
            x0 = 0
        if x1 >= W:
            x1 = W - 1
        if x1 < x0:
            return
        n = x1 - x0 + 1
        base = (y * W + x0) * 3
        if alpha >= 1.0:
            self.pix[base:base + 3 * n] = bytes((r, g, b)) * n
        else:
            p = self.pix
            for k in range(n):
                i = base + 3 * k
                p[i] = int(p[i] + (r - p[i]) * alpha)
                p[i + 1] = int(p[i + 1] + (g - p[i + 1]) * alpha)
                p[i + 2] = int(p[i + 2] + (b - p[i + 2]) * alpha)
        if mark:
            m = self.mask
            row = y * W
            m[row + x0:row + x1 + 1] = b"\x01" * n

    # -- shapes ---------------------------------------------------------
    def ellipse(self, cx, cy, rx, ry, color, alpha=1.0, shear=0.0,
                mark=False):
        """Anti-aliased filled ellipse. shear slants it (floppy ears)."""
        r, g, b = color
        if rx <= 0 or ry <= 0:
            return
        y0 = max(0, int(math.floor(cy - ry)))
        y1 = min(H - 1, int(math.ceil(cy + ry)))
        for y in range(y0, y1 + 1):
            dy = (y + 0.5 - cy) / ry
            if dy <= -1.0 or dy >= 1.0:
                continue
            hw = rx * math.sqrt(1.0 - dy * dy)
            ccx = cx + shear * (y + 0.5 - cy)
            ix0 = int(math.ceil(ccx - hw))
            ix1 = int(math.floor(ccx + hw - 1.0))
            self._fill_span(y, ix0, ix1, r, g, b, alpha, mark)
            # soft edge pixels, one column each side
            for x in (ix0 - 1, ix1 + 1):
                if 0 <= x < W:
                    cov = _clamp01(hw + 0.5 - abs(x + 0.5 - ccx))
                    if cov > 0.0:
                        self._blend_px(x, y, r, g, b, alpha * cov)
                        if mark and cov > 0.5:
                            self.mask[y * W + x] = 1

    def circle(self, cx, cy, rad, color, alpha=1.0, mark=False):
        self.ellipse(cx, cy, rad, rad, color, alpha, 0.0, mark)

    def rect(self, x0, y0, x1, y1, color, alpha=1.0):
        r, g, b = color
        for y in range(max(0, y0), min(H, y1 + 1)):
            self._fill_span(y, x0, x1, r, g, b, alpha, False)

    def vgrad(self, y0, y1, top, bottom):
        """Vertical gradient band."""
        for y in range(max(0, y0), min(H, y1 + 1)):
            t = (y - y0) / max(1, (y1 - y0))
            c = (_lerp(top[0], bottom[0], t),
                 _lerp(top[1], bottom[1], t),
                 _lerp(top[2], bottom[2], t))
            self._fill_span(y, 0, W - 1, c[0], c[1], c[2], 1.0, False)

    def poly(self, pts, color, alpha=1.0):
        """Scanline polygon fill (even-odd)."""
        r, g, b = color
        ys = [p[1] for p in pts]
        y0 = max(0, int(math.floor(min(ys))))
        y1 = min(H - 1, int(math.ceil(max(ys))))
        n = len(pts)
        for y in range(y0, y1 + 1):
            yc = y + 0.5
            xs = []
            for i in range(n):
                x0, yy0 = pts[i]
                x1, yy1 = pts[(i + 1) % n]
                if (yy0 <= yc < yy1) or (yy1 <= yc < yy0):
                    t = (yc - yy0) / (yy1 - yy0)
                    xs.append(x0 + t * (x1 - x0))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self._fill_span(y, int(math.ceil(xs[k])),
                                int(math.floor(xs[k + 1])), r, g, b,
                                alpha, False)

    def thick_line(self, x0, y0, x1, y1, width, color, alpha=1.0):
        """A line drawn as a chain of discs (round caps)."""
        dx = x1 - x0
        dy = y1 - y0
        steps = int(max(abs(dx), abs(dy))) + 1
        rad = width / 2.0
        for s in range(steps + 1):
            t = s / max(1, steps)
            self.circle(x0 + dx * t, y0 + dy * t, rad, color, alpha)

    def polyline(self, pts, width, color, alpha=1.0):
        for i in range(len(pts) - 1):
            self.thick_line(pts[i][0], pts[i][1], pts[i + 1][0],
                            pts[i + 1][1], width, color, alpha)

    def arc(self, cx, cy, rad, a0, a1, width, color, alpha=1.0):
        pts = []
        steps = max(4, int(abs(a1 - a0) / 6.0))
        for s in range(steps + 1):
            a = math.radians(a0 + (a1 - a0) * s / steps)
            pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
        self.polyline(pts, width, color, alpha)

    # -- texture --------------------------------------------------------
    def speckle(self):
        """Deterministic fur speckle: only where the fur mask is set."""
        pix = self.pix
        mask = self.mask
        for y in range(H):
            row = y * W
            for x in range(W):
                if mask[row + x]:
                    h = ((x * 374761393) ^ (y * 668265263)) & 1023
                    if h < 34:
                        i = (row + x) * 3
                        pix[i] = int(pix[i] * 0.90)
                        pix[i + 1] = int(pix[i + 1] * 0.90)
                        pix[i + 2] = int(pix[i + 2] * 0.90)
                    elif h > 990:
                        i = (row + x) * 3
                        pix[i] = min(255, int(pix[i] * 1.07))
                        pix[i + 1] = min(255, int(pix[i + 1] * 1.07))
                        pix[i + 2] = min(255, int(pix[i + 2] * 1.07))


# --- small props -----------------------------------------------------------

def draw_eye(c, ex, ey, rad):
    """One big glossy puppy eye: dark iris, double sparkle, soft lid."""
    c.circle(ex, ey, rad, BROWN)
    c.circle(ex, ey, rad * 0.82, (30, 18, 10))
    c.circle(ex - rad * 0.34, ey - rad * 0.38, rad * 0.34, WHITE)
    c.circle(ex + rad * 0.30, ey + rad * 0.34, rad * 0.14, WHITE)
    # gentle upper lid line, fur coloured, so the eye sits in the face
    c.arc(ex, ey - rad * 0.12, rad * 1.12, 195, 345, 7, GOLD_DARK)


def draw_paw(c, px, py, rx=74, ry=44, tilt=0.0):
    c.ellipse(px, py, rx, ry, CREAM, mark=True)
    c.ellipse(px, py - ry * 0.28, rx * 0.86, ry * 0.62, GOLD_LIGHT,
              mark=True)
    # two toe seams
    for dx in (-rx * 0.32, rx * 0.32):
        c.thick_line(px + dx, py - ry * 0.55, px + dx + tilt,
                     py + ry * 0.55, 5, BROWN_SOFT, 0.55)


# --- the puppy -------------------------------------------------------------

def draw_puppy(c, head=(512, 430), head_r=(218, 198), body=(512, 720, 235, 185),
               belly=(512, 760, 150, 125), paws=((425, 865), (599, 865)),
               tongue=False, tilt=0):
    """Front-facing golden puppy. tilt shifts the face a touch sideways,
    which reads as a cute head tilt without rotating the whole head."""
    hx, hy = head
    hrx, hry = head_r
    tx = tilt  # face offset: eyes / muzzle / nose shift together
    bx, by, brx, bry = body

    # floppy ears first: their tops hide behind the head
    c.ellipse(hx - 192, hy + 40, 74, 138, GOLD_DARK,
              shear=-0.28, mark=True)
    c.ellipse(hx + 192, hy + 40, 74, 138, GOLD_DARK,
              shear=0.28, mark=True)
    c.ellipse(hx - 186, hy + 58, 40, 96, (217, 168, 96),
              shear=-0.28, mark=True)
    c.ellipse(hx + 186, hy + 58, 40, 96, (217, 168, 96),
              shear=0.28, mark=True)

    # body + belly
    c.ellipse(bx, by, brx, bry, GOLD, mark=True)
    ex, ey, erx, ery = belly
    c.ellipse(ex, ey, erx, ery, CREAM, mark=True)
    # chest fluff scallops
    for (fx, fy, fr) in ((bx - 84, by - bry + 44, 30),
                         (bx, by - bry + 26, 34),
                         (bx + 84, by - bry + 44, 30)):
        c.circle(fx, fy, fr, CREAM, mark=True)

    # head
    c.ellipse(hx, hy, hrx, hry, GOLD, mark=True)
    # forehead tuft
    for (fx, fy, fr) in ((hx - 44, hy - hry + 16, 26),
                         (hx, hy - hry + 4, 30),
                         (hx + 44, hy - hry + 16, 26)):
        c.circle(fx, fy, fr, GOLD_LIGHT, mark=True)
    # soft top light + chin shadow for roundness
    c.ellipse(hx - 30, hy - hry + 62, 120, 52, GOLD_LIGHT, 0.35)
    c.ellipse(hx + tx, hy + hry - 46, 130, 34, FUR_SHADOW, 0.18)

    # eyes: big, glossy, slightly wide-set for the puppy look
    draw_eye(c, hx - 86 + tx, hy - 48, 38)
    draw_eye(c, hx + 86 + tx, hy - 48, 38)
    # brows: soft cream arcs above the eyes
    c.arc(hx - 86 + tx, hy - 96, 34, 200, 340, 9, GOLD_LIGHT)
    c.arc(hx + 86 + tx, hy - 96, 34, 200, 340, 9, GOLD_LIGHT)

    # muzzle, nose, mouth
    c.ellipse(hx + tx, hy + 78, 118, 78, CREAM, mark=True)
    c.ellipse(hx + tx, hy + 44, 46, 32, NOSE)
    c.ellipse(hx + tx - 13, hy + 34, 13, 8, WHITE, 0.85)
    c.thick_line(hx + tx, hy + 74, hx + tx, hy + 96, 6, BROWN_SOFT)
    c.arc(hx + tx - 34, hy + 92, 30, 15, 165, 6, BROWN_SOFT)
    c.arc(hx + tx + 34, hy + 92, 30, 15, 165, 6, BROWN_SOFT)
    if tongue:
        c.ellipse(hx + tx, hy + 128, 27, 34, TONGUE)
        c.thick_line(hx + tx, hy + 106, hx + tx, hy + 150, 4,
                     (200, 90, 100), 0.7)

    # blush
    c.ellipse(hx - 138 + tx, hy + 52, 34, 20, PINK, 0.38)
    c.ellipse(hx + 138 + tx, hy + 52, 34, 20, PINK, 0.38)

    # back paws peeking out at the sides
    c.ellipse(bx - 196, by + bry - 18, 56, 30, GOLD, mark=True)
    c.ellipse(bx + 196, by + bry - 18, 56, 30, GOLD, mark=True)

    # front paws
    for (px, py) in paws:
        draw_paw(c, px, py)


# --- scene -------------------------------------------------------------------

def scene_box(c):
    """Milo peeking out of a cardboard box, tongue out."""
    c.vgrad(0, 1024, (214, 234, 244), (246, 232, 200))
    c.ellipse(512, 520, 520, 440, (255, 248, 220), 0.12)
    c.ellipse(512, 520, 420, 360, (255, 248, 220), 0.18)
    # floor
    c.rect(0, 880, 1023, 1023, (196, 152, 102))
    # box: back rim, then the front face (no flaps: they read as wings)
    c.poly([(238, 690), (786, 690), (830, 640), (194, 640)],
           (168, 122, 76))
    c.rect(238, 690, 786, 962, (200, 155, 106))
    c.rect(238, 690, 786, 706, (168, 122, 76))
    # little red heart on the box
    c.circle(478, 838, 24, (214, 84, 84))
    c.circle(546, 838, 24, (214, 84, 84))
    c.poly([(458, 852), (566, 852), (512, 912)], (214, 84, 84))
    # Milo sitting in the box, paws draped over the rim
    draw_puppy(c, head=(512, 452), head_r=(212, 192),
               body=(512, 700, 225, 170), belly=(512, 736, 145, 118),
               paws=((398, 716), (626, 716)), tongue=True, tilt=-8)
    # box front overlaps the body bottom, so the puppy sits INSIDE
    c.rect(238, 760, 786, 962, (200, 155, 106))
    c.rect(238, 760, 786, 774, (168, 122, 76))
    c.circle(478, 838, 24, (214, 84, 84))
    c.circle(546, 838, 24, (214, 84, 84))
    c.poly([(458, 852), (566, 852), (512, 912)], (214, 84, 84))
    # paws back on top of the rim after the redraw
    draw_paw(c, 398, 716)
    draw_paw(c, 626, 716)


# --- PNG writer ------------------------------------------------------------

def png_bytes(pix):
    raw = bytearray()
    stride = W * 3
    prev = bytearray(stride)
    best = None
    for filt in (0, 2):
        raw = bytearray()
        prev = bytearray(stride)
        for y in range(H):
            row = pix[y * stride:(y + 1) * stride]
            raw.append(filt)
            if filt == 0:
                raw += row
            else:
                for k in range(stride):
                    raw.append((row[k] - prev[k]) & 0xFF)
            prev = row
        comp = zlib.compress(bytes(raw), 9)
        if best is None or len(comp) < len(best):
            best = comp
    out = bytearray(b"\x89PNG\r\n\x1a\n")
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    out += struct.pack(">I", 13) + b"IHDR" + ihdr
    out += struct.pack(">I", zlib.crc32(b"IHDR" + ihdr) & 0xFFFFFFFF)
    out += struct.pack(">I", len(best)) + b"IDAT" + best
    out += struct.pack(">I", zlib.crc32(b"IDAT" + best) & 0xFFFFFFFF)
    out += struct.pack(">I", 0) + b"IEND"
    out += struct.pack(">I", zlib.crc32(b"IEND") & 0xFFFFFFFF)
    return bytes(out)


def main():
    c = Canvas()
    scene_box(c)
    c.speckle()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(png_bytes(c.pix))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
