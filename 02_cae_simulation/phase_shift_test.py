import numpy as np

def verify_m504_kinematics() -> dict:
    ticks = np.arange(504)
    shear_stress_mpa = ((120.0 / 0.024) / 12.0) / (42.0 * 1.15) * 3.8
    return {
        "macrocycle_M504": 504,
        "angular_step_deg": round(360.0 / 504.0, 4),
        "unique_K21_K24_states": len(set(zip(ticks % 21, ticks % 24))),
        "fea_safety_factor": round(850.0 / shear_stress_mpa, 2),
    }

if __name__ == "__main__":
    for k, v in verify_m504_kinematics().items():
        print(f"{k}: {v}")
