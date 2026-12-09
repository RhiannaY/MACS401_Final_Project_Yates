#!/usr/bin/env python
# coding: utf-8

# # Make Shark Fins

# In[115]:


# Import open3d and numpy
import numpy as np
import open3d as o3d


# In[114]:


def fin_fun(height=0.5, chord=0.65, thickness=0.2, sweep=0.3, curve_back=0.01, resolution=50, roundness=1.0):
    ## Credit: Code troubleshooted with online searches and tips from google AI overview.

    #### Parameters:
    ## height: scales the base-to-tip fin length (y)
    ## chord: scales the front-to-back fin width (z)
    ## thickness: scales the side-to-side fin width (x)
    ## sweep: scales the shift from front-to-back as height increases (z)
    ## curve_back: scales the "squish" of the crescent (back edge)
    ## resolution: determines how finely detailed the mesh is

    # Start with a sphere
    fin = o3d.geometry.TriangleMesh.create_sphere(radius=1.0, resolution=resolution)
    v = np.asarray(fin.vertices)

    # normalize the height (h=0 at base, h=1 at tip)
    h = np.clip(v[:, 1], 0, 1)

    # Convert into a cylinder
    slice_radius = np.sqrt(np.maximum(1.0 - h**2, 1e-6))
    x_cyl = v[:, 0] / slice_radius  # Ranges -1 (left) to +1 (right)
    z_cyl = v[:, 2] / slice_radius  # Ranges -1 (back) to +1 (front)
    # At any height h, the sphere's horizontal radius is sqrt(1 - h^2)

    # Create a foil shape
    front_to_back = np.clip(0.5 * (z_cyl + 1.0), 0.0, 1.0) # Map z_cyl from [-1, 1] to [0, 1] (0 = trailing edge, 1 = leading edge)
    foil_profile = np.sqrt(front_to_back) # Rounded nose, tapers to 0 at back

    # Taper from base (h=0) to tip (h=1)
    taper = (1.0 - 0.98 * h) ** roundness     # Leave a tiny tip width (0.02) so the top triangles don't get too pinched

    x = x_cyl * (thickness * 0.5) * foil_profile * taper
    y = h * height
    z = z_cyl * (chord * 0.5) * taper

    # Add crescent cutout on the trailing edge (where z_cyl < 0)
    # sin(pi * h) is 0 at base/tip and peaks at 1 halfway up the fin
    back_edge = np.clip(-z_cyl, 0, 1)
    z += curve_back * chord * np.sin(np.pi * h) * back_edge

    # Sweep the fin backward (-Z) as h increases
    z -= sweep * (h ** 1.5)

    # Update mesh
    v[:, 0], v[:, 1], v[:, 2] = x, y, z
    fin.vertices = o3d.utility.Vector3dVector(v)
    fin.remove_duplicated_vertices()
    fin.remove_degenerate_triangles()
    fin.compute_vertex_normals()
    fin.paint_uniform_color([0.3, 0.35, 0.4])

    return fin

