# Spherical_Gear_Euler_504 (`v2.0.0`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25024807.svg)](https://doi.org/10.5281/zenodo.25024807)

**3-DOF Klein-Geodesic (`G168`) & Barrel-Spline (`M504`) Mechanical Transmissions**

*To the memory of my grandpa — a mechanic with absolute pitch, my pedantic romantic, an archive of meaning.*

> *"The Universe does not play dice. Not its scale."*

---

## Kinematic & Conceptual Bridge (`Mechanics` × `Spherical-Gear`)

- **Discrete Determinism:** Both repositories eliminate branching—in silicon (`branchless` x86-64 NASM) and in hardware (positive-drive cams and geodesic splines).
- **Scale & Factor 3 ($M_{504} = 3 \times 168$):** `Mechanics` implements the local 3-step finite state machine (`cell_i`, `turns_to_close = 3`) with `!i` phase inversion at origin `0` ("Pyramid"). `Spherical-Gear` scales this logic into a continuous 3-DOF geodesic manifold ($G_{168}$) and high-torque ($120\text{ N}\cdot\text{m}$) barrel spline ($K_{24}$).
- **A/D → Core → D/A Pipeline:** The `cell_i` step integrator accumulates discrete `mod_4` strokes (`0, 6, 3 mm`) into calibrated `12 mm` mechanical impulses that index the $M_{504}$ phase state without backlash.


## Unified Ecosystem Map
1. **`Euler-kernel`** (`v1.0.0` | DOI: `10.5281/zenodo.24680285`): Formal Lean 4 verification, wheel algebra $\mathcal{W}$ ($\Omega = 0/0$), and choice-cancellation operator `!i`.
2. **`Goryunov-Hawking-Universe`** (`v2.2.4` | DOI: `10.5281/zenodo.24691419`): Macrocycle $M_{504} = 21 \times 24 = 3 \times 168$, $PSL(2,7)$ symmetry, and physical invariants.
3. **`GAUDI`** (`Da-Vinchi-Gaudi` `v1.1.0` | DOI: `10.5281/zenodo.24723558`): Branchless 64-byte x86-64 silicon pipeline for dynamical invariants.
4. **`Spherical_Gear_Euler_504`** *(This Repository, `v2.0.0`)*: High-torque ($120\text{ N}\cdot\text{m}$) 3-DOF geodesic spherical gears and barrel-crowned cardan splines discretized on $M_{504}$ ($360^\circ / 504 \approx 0.7143^\circ$).
5. **`Tactile !i Dissonance`** (`Tactile-Dissonance` `v1.0.0`): Parametric acousto-mechanical resonators materializing `!i` in human mechanoreception.

## Repository Architecture
- `00_core_kernel/` — Branchless x86-64 NASM flag generator (`euler_kernel_x86_64.asm`) for `K21`, `K24`, `G168`, and `M504`.
- `01_cad_generation/` — Parametric STL generators for 3-DOF Klein-geodesic spherical gears (`geodesic_g168_m504.py`) and 24x21 barrel-crowned cardan splines (`barrel_splines_k24.py`).
- `02_cae_simulation/` — Phase-shift kinematics and FEA safety-factor verification (`phase_shift_test.py`).
- `03_plm_documentation/` — ISO 1328-1 Grade 6 BOM (`bom.csv`) for 5-axis CNC milling and SLM metal printing.
- `00_core_kernel/` — Branchless x86-64 NASM kernel & 3-step `cell_i` solver (`cell_i_step_solver.asm`).
- `01_cad_generation/` — Parametric STL generators for M504 transmissions & `cell_i` cam-integrator (`cell_i_cam_integrator.py`).
- `02_cae_simulation/` — Phase-shift & 8-cell cascade torque verification (`cell_i_cascade_kinematics.py`).
- `03_plm_documentation/` — DIN/ISO BOM tables (`bom_cell_i_cascade.csv`).


## Author
- **Sergey Loginov** (`GitHub: ma555ter` | ORCID: `0009-0004-1837-2053`)
