import numpy as np
try:
    import trimesh
except ImportError:
    trimesh = None

def generate_barrel_spline_mesh(r_pitch=24.0, tooth_height=2.2, teeth_k24=24, slices_k21=21, length=42.0, crown_drop=0.65):
    if trimesh is None:
        raise RuntimeError("pip install trimesh")
    n_theta = teeth_k24 * 12
    theta = np.linspace(0.0, 2.0 * np.pi, n_theta, endpoint=False)
    z_vals = np.linspace(-length / 2.0, length / 2.0, slices_k21)
    tooth_profile = np.tanh(2.5 * np.sin(teeth_k24 * theta)) * (tooth_height / 2.0)
    vertices = np.vstack([
        np.column_stack([
            (r_pitch + tooth_profile + crown_drop * (1.0 - (z / (length / 2.0))**2)) * np.cos(theta),
            (r_pitch + tooth_profile + crown_drop * (1.0 - (z / (length / 2.0))**2)) * np.sin(theta),
            np.full_like(theta, z)
        ]) for z in z_vals
    ])
    faces = []
    for i in range(slices_k21 - 1):
        for j in range(n_theta):
            jn = (j + 1) % n_theta
            faces.extend([[i*n_theta+j, i*n_theta+jn, (i+1)*n_theta+j], [i*n_theta+jn, (i+1)*n_theta+jn, (i+1)*n_theta+j]])
    return trimesh.Trimesh(vertices=vertices, faces=np.array(faces), process=True)

if __name__ == "__main__":
    m = generate_barrel_spline_mesh()
    m.export("barrel_splines_k24_m504.stl")
