import numpy as np
try:
    import trimesh
except ImportError:
    trimesh = None

def generate_spherical_geodesic_mesh(r_sphere=60.0, tooth_amp=2.8, n_meridians=24, n_parallels=21):
    if trimesh is None:
        raise RuntimeError("pip install trimesh")
    u = np.linspace(0.0, 2.0 * np.pi, n_meridians * 4, endpoint=False)
    v = np.linspace(0.05 * np.pi, 0.95 * np.pi, n_parallels * 4)
    uu, vv = np.meshgrid(u, v)
    r = r_sphere + tooth_amp * np.sin(n_meridians * uu) * np.sin(n_parallels * vv)
    x, y, z = r * np.sin(vv) * np.cos(uu), r * np.sin(vv) * np.sin(uu), r * np.cos(vv)
    rows, cols = x.shape
    vertices = np.column_stack([x.ravel(), y.ravel(), z.ravel()])
    faces = []
    for i in range(rows - 1):
        for j in range(cols):
            jn = (j + 1) % cols
            faces.extend([[i*cols+j, (i+1)*cols+j, i*cols+jn], [i*cols+jn, (i+1)*cols+j, (i+1)*cols+jn]])
    return trimesh.Trimesh(vertices=vertices, faces=np.array(faces), process=True)

if __name__ == "__main__":
    m = generate_spherical_geodesic_mesh()
    m.export("geodesic_g168_m504.stl")
