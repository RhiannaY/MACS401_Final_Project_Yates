#!/usr/bin/env python
# coding: utf-8

# # Make hammerhead head

# In[5]:


# Import open3d, numpy, copy
import numpy as np
import open3d as o3d
import copy


# In[3]:


def head_fun():
    # Make the head by flattening a sphere; refer to previous notes for info
    head = o3d.geometry.TriangleMesh.create_sphere(radius=0.5, resolution=60)
    v_head = np.asarray(head.vertices)

    # Squish
    ## Make a matrix to squish the head
    matrix = [[1.0, 0.0, 0.0, 0.0], # x-value
         [0.0, 0.3, 0.0, 0.0], # y-value
         [0.0, 0.0, 0.5, 0.0], # z-value
         [0.0, 0.0, 0.0, 1.0]]

    # Squish it via transformations using the matrix
    head.transform(matrix)

    # Make rounded, rectangular corner pieces to be the eyes.
    reye = o3d.geometry.TriangleMesh.create_sphere(radius=0.5, resolution=60)
    v_reye = np.asarray(reye.vertices)

    # Squish
    eye_matrix = [[0.2, 0.0, 0.0, 0.0], # x-value
         [0.0, 0.2, 0.0, 0.0], # y-value
         [0.0, 0.0, 0.3, 0.0], # z-value
         [0.0, 0.0, 0.0, 1.0]]

    # Transform
    reye.transform(eye_matrix)

    # Copy
    leye = copy.deepcopy(reye)

    # Translate (move)
    reye = reye.translate((-0.5, 0.0, 0.0), relative=True)
    leye = leye.translate((0.5, 0.0, 0.0), relative=True)

    # Visualize
    head = head + reye + leye
    head.compute_vertex_normals()

    return head

