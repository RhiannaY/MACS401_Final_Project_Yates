#!/usr/bin/env python
# coding: utf-8

# # Make Wobblegong Head

# In[1]:


# Import open3d, numpy, copy
import numpy as np
import open3d as o3d
import copy


# In[ ]:


def wg_fun():
    # Make the head by flattening a sphere; refer to previous notes for info
    head = o3d.geometry.TriangleMesh.create_sphere(radius=0.5, resolution=60)
    v_head = np.asarray(head.vertices)

    # Squish
    ## Make a matrix to squish the head
    matrix = [[1.0, 0.0, 0.0, 0.0], # x-value
         [0.0, 0.3, 0.0, 0.0], # y-value
         [0.0, 0.0, 1.0, 0.0], # z-value
         [0.0, 0.0, 0.0, 1.0]]

    # Squish it via transformations using the matrix
    head.transform(matrix)

    # Taper height (y) based on length (z)
    vertices = np.asarray(head.vertices)
    z = vertices[:, 2]

    # Normalize z so front (+0.5) is 0.0 and back (-0.5) is 1.0
    t = (0.5 - z) / 1.0

    # Scale head from tip to back
    y_scale = 0.4 + 1.4 * t
    vertices[:, 1] *= y_scale

    # Widen x slightly toward the back for a broad wobbegong head
    x_scale = 0.8 + 0.5 * t
    vertices[:, 0] *= x_scale

    # Save modified vertices back to the mesh and recalculate normals
    head.vertices = o3d.utility.Vector3dVector(vertices)
    head.compute_vertex_normals()


    # Visualize
    head = head
    head.compute_vertex_normals()

    return head



