#!/usr/bin/env python3
"""
Zero-Dependency 2D/3D Kinematic SVG & PNG Trajectory Generator (Pure Mechanics)
Plots pitch circles (z1=21 / z2=24, G_168 sync), 7-lobe Omega cam profile,
and 3D 504-tick helical scale unfolding (7 x 72 = 504) using standard math only.
"""
import math
import os

def generate_svg(out_svg="viz/mechanics_contour_504.svg"):
    w, h = 920, 420
    lines = [
        f'<svg xmlns="http://w3.org" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="background:#0d1117;font-family:monospace">',
        '<text x="230" y="26" fill="#c9d1d9" font-size="13" font-weight="bold" text-anchor="middle">2D Kinematics: z1=21 / z2=24 &amp; 7-Lobe Omega Cam</text>',
        '<text x="690" y="26" fill="#c9d1d9" font-size="13" font-weight="bold" text-anchor="middle">3D Contour 504: 7 x 72 Spiral &amp; Omega Gates</text>',
        '<rect x="15" y="38" width="430" height="365" rx="8" fill="#161b22" stroke="#30363d"/>',
        '<rect x="475" y="38" width="430" height="365" rx="8" fill="#161b22" stroke="#30363d"/>'
    ]

    # Left panel: Pitch circles z1=21 (r=63), z2=24 (r=72)
    cx1, cy1, r1, r2 = 165.0, 215.0, 63.0, 72.0
    cx2 = cx1 + r1 + r2
    lines.append(f'<circle cx="{cx1}" cy="{cy1}" r="{r1}" fill="none" stroke="#58a6ff" stroke-width="1.6" stroke-dasharray="5,4"/>')
    lines.append(f'<circle cx="{cx2}" cy="{cy1}" r="{r2}" fill="none" stroke="#3fb950" stroke-width="1.6" stroke-dasharray="5,4"/>')

    # Epitrochoid meshing trajectory (G_168)
    ep_pts = []
    for k in range(1200):
        t = 8.0 * 2.0 * math.pi * k / 1200.0
        x = cx1 + 0.42 * ((r1 + r2) * math.cos(t / 8.0) - 22.0 * math.cos((1.0 + 24.0 / 21.0) * t / 8.0))
        y = cy1 + 0.42 * ((r1 + r2) * math.sin(t / 8.0) - 22.0 * math.sin((1.0 + 24.0 / 21.0) * t / 8.0))
        ep_pts.append(f"{x:.1f},{y:.1f}")
    lines.append(f'<polyline points="{" ".join(ep_pts)}" fill="none" stroke="#d2a8ff" stroke-width="0.9" opacity="0.6"/>')

    # 7-Lobe Omega cam profile inside z1
    cam_pts = []
    for k in range(720):
        th = 2.0 * math.pi * k / 720.0
        lobe = (1.0 - abs(((7.0 * th / (2.0 * math.pi)) % 1.0) - 0.5) * 2.0) ** 1.6
        rc = 32.0 + 11.0 * lobe
        cam_pts.append(f"{cx1 + rc * math.cos(th):.1f},{cy1 + rc * math.sin(th):.1f}")
    lines.append(f'<polygon points="{" ".join(cam_pts)}" fill="none" stroke="#ff7b72" stroke-width="2.2"/>')

    # 7 Omega reset gates
    for j in range(7):
        ang = 2.0 * math.pi * j / 7.0
        gx, gy = cx1 + 43.0 * math.cos(ang), cy1 + 43.0 * math.sin(ang)
        lines.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="4.2" fill="#ffa657"/>')

    lines.append('<text x="30" y="388" fill="#8b949e" font-size="10">z1=21 (Staccato) | z2=24 (Legato) | Sync G_168 | i(7)=Omega</text>')

    # Right panel: Isometric 3D 504-tick helical spiral (72 turns)
    ox, oy = 690.0, 355.0
    helix_pts = []
    for k in range(2520):
        tick = 504.0 * k / 2520.0
        ang = 2.0 * math.pi * tick / 7.0
        z_step = tick / 7.0  # 0..72
        rad = 55.0 + 14.0 * math.sin(7.0 * ang) + 0.45 * z_step
        x3 = rad * math.cos(ang)
        y3 = rad * math.sin(ang)
        sx = ox + x3 * 0.866 - y3 * 0.5
        sy = oy + (x3 * 0.5 + y3 * 0.866) * 0.35 - z_step * 3.7
        helix_pts.append(f"{sx:.1f},{sy:.1f}")
    lines.append(f'<polyline points="{" ".join(helix_pts)}" fill="none" stroke="#79c0ff" stroke-width="1.1" opacity="0.88"/>')

    for n in range(73):
        rad = 55.0 + 0.45 * n
        sx = ox + rad * 0.866
        sy = oy + rad * 0.5 * 0.35 - n * 3.7
        lines.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="2.6" fill="#ff7b72"/>')

    lines.append('<text x="490" y="388" fill="#8b949e" font-size="10">504 Ticks = 72 Orbits x 7 | |det M|=1 | Horizon N = 72*4 - 1 = 287</text>')
    lines.append('</svg>')

    os.makedirs(os.path.dirname(out_svg), exist_ok=True)
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"[MECHANICS VIZ] Generated zero-dependency 2D/3D vector diagram: {out_svg}")

if __name__ == "__main__":
    generate_svg()
