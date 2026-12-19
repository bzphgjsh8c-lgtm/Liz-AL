"""Build the brass transit token for the opening shot, in model units."""
from pathlib import Path

import numpy as np
import open3d as o3d
import pyvista as pv
import trimesh

OUT = Path("out/studio")


def test_token():
    # Closed profile with two small bevels. Revolve around Z.
    profile = [[.19, 0], [.96, 0], [1, .035], [1, .10],
               [.965, .135], [.19, .135], [.16, .11], [.16, .025], [.19, 0]]
    mesh = trimesh.creation.revolve(profile, sections=128)
    assert mesh.is_volume and mesh.is_watertight and mesh.euler_number == 0
    mesh.export(OUT / "token.stl")
    body = pv.read(OUT / "token.stl").clean()
    assert body.n_open_edges == 0
    assert np.isclose(body.volume, mesh.volume, rtol=1e-5)
    section = body.slice(normal="z", origin=(0, 0, .075))
    assert len(np.unique(section.connectivity()["RegionId"])) == 2
    path = OUT / "token.ply"
    body.save(path)
    surface = o3d.io.read_triangle_mesh(str(path))
    assert surface.is_watertight() and surface.is_orientable()
    assert np.isclose(surface.get_volume(), mesh.volume, rtol=1e-5)
    cloud = surface.sample_points_uniformly(number_of_points=4096)
    reduced = cloud.voxel_down_sample(.07)
    assert 300 < len(reduced.points) < 4096
    print("Transit token", body.n_cells, "faces, volume", round(body.volume, 5))
