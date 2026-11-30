import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 6))
fig.patch.set_facecolor('white')

scales = [
    (4, 3, '#3498db', 'Layer n=4 (F_4 = 3)'),
    (5, 5, '#9b59b6', 'Layer n=5 (F_5 = 5)'),
    (6, 8, '#e67e22', 'Layer n=6 (F_6 = 8)')
]
max_r = 9.2

for j in range(7):
    angle = 2 * np.pi * j / 7
    ax1.plot([0, max_r * np.cos(angle)], [0, max_r * np.sin(angle)], color='#bdc3c7', linestyle='--', lw=1)
    lx, ly = (max_r + 0.7) * np.cos(angle), (max_r + 0.7) * np.sin(angle)
    lbl = r'$\lambda^0 / \Omega$' if j == 0 else rf'$\lambda^{j}$'
    ax1.text(lx, ly, lbl, ha='center', va='center', fontsize=10, fontweight='bold', color='#c0392b' if j == 0 else '#555')

ax1.plot([0, max_r],, color='#e74c3c', lw=2, alpha=0.65, label=r'Singularity axis $\iota(7) = \Omega$')

for n, r_val, col, lbl in scales:
    angles = np.linspace(0, 2 * np.pi, 8)
    radii = np.linspace(r_val, r_val * 1.15, 8)
    ax1.scatter(radii[:-1] * np.cos(angles[:-1]), radii[:-1] * np.sin(angles[:-1]), color=col, s=45, zorder=4, edgecolors='white')
    theta_fine = np.linspace(0, 2 * np.pi * (6 / 7), 120)
    r_fine = np.linspace(r_val, r_val * (1 + 0.15 * 6 / 7), 120)
    ax1.plot(r_fine * np.cos(theta_fine), r_fine * np.sin(theta_fine), color=col, lw=2.2, label=lbl, zorder=3)

omega_r = [3 * 1.15, 5 * 1.15, 8 * 1.15]
ax1.scatter(omega_r,, color='#e74c3c', s=95, marker='D', zorder=5, edgecolors='black', label=r'Reset nodes $\Omega$ ($j=7$)')

ax1.set_xlim(-10.8, 10.8)
ax1.set_ylim(-10.8, 10.8)
ax1.set_aspect('equal')
ax1.set_title(r'1. Orbital Spiral $\mathbb{Z}_7$ & Shift via $\Omega$', fontsize=11.5, fontweight='bold')
ax1.legend(loc='lower left', fontsize=8)

n_vals = np.arange(1, 10)
fib_vals =
ax2.plot(n_vals, fib_vals, marker='o', color='#2c3e50', lw=2, label=r'Fibonacci grid $F_n$')
ax2.scatter(,, color='#e74c3c', s=130, zorder=5, edgecolors='black')
ax2.annotate(r'Resonance node $k_{21} = F_8 = 21$', xy=(8, 21), xytext=(3.1, 24),
             fontsize=9, fontweight='bold', color='#c0392b',
             bbox=dict(boxstyle='round,pad=0.35', facecolor='#fadbd8', edgecolor='#e74c3c'),
             arrowprops=dict(arrowstyle='->', color='#e74c3c', lw=1.8))

ax2.set_xticks(n_vals)
ax2.set_ylim(0, 38)
ax2.grid(True, linestyle=':', alpha=0.6)
ax2.set_title(r'2. Scale Shift $F_n$ & Node $k_{21}$', fontsize=11.5, fontweight='bold')
ax2.legend(loc='upper left', fontsize=9)

plt.tight_layout()
plt.savefig('euler_kernel_trajectory.svg', format='svg', bbox_inches='tight')
plt.savefig('euler_kernel_trajectory.png', format='png', bbox_inches='tight', dpi=300)
