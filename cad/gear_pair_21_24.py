#!/usr/bin/env python3
import math

def gear_path(cx, cy, z, m):
    r = (z * m) / 2.0
    ro, rr = r + m, r - 1.25 * m
    pts = []
    step = 2.0 * math.pi / z
    for i in range(z):
        a0 = i * step
        angles = [a0, a0+0.2*step, a0+0.3*step, a0+0.5*step, a0+0.6*step, a0+0.8*step]
        radii = [rr, rr, ro, ro, rr, rr]
        for a, rad in zip(angles, radii):
            pts.append(f"{cx + rad*math.cos(a):.2f},{cy + rad*math.sin(a):.2f}")
    return "M " + " L ".join(pts) + " Z"

p1 = gear_path(120, 120, 21, 4.0)
p2 = gear_path(210, 120, 24, 4.0)
svg = f"<svg xmlns='http://w3.org' viewBox='0 0 360 240'><rect width='100%' height='100%' fill='#fff'/><path d='{p1}' fill='#fadbd8' stroke='#c0392b'/><path d='{p2}' fill='#d4efdf' stroke='#1e8449'/></svg>"
open("cad/gear_pair_21_24.svg", "w").write(svg)
print("[OK] Gear pair z1=21 & z2=24 SVG generated (LCM = 168)")
