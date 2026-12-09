#!/usr/bin/env python
# coding: utf-8

# # Drag Intensity Function

# In[2]:


# Import open3d, numpy, matplotlib, and pandas
import numpy as np
import matplotlib.pyplot as plt
import open3d as o3d


# In[14]:


def drag_fun(model = 'shark_v4.ply', direction = [0.0, 0.0, 1.0], c = "jet"):

    #### Parameters:
    ## model: poincloud model of shark (script)
    ## direction: array containing three directions ([x, y, z])
    ## c: cmap color (script)




    # I would like a model that demonstrates where drag force is most intense on each of my sharks.

    # Load point cloud
    shark = o3d.io.read_point_cloud(model)

    # Now, get surface normals (perpendicular vectors)
    shark.estimate_normals(
    ## KDTree makes searching quicker because it looks only at the max_nn points 
    ## in the given radius to quickly search through neighbors
    search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=100) 
    )

    # Make them all point the same way out (o3d doesn't know which direction to point the vectors otherwise)
    shark.orient_normals_consistent_tangent_plane(k=15)

    # Grab them
    normals = np.asarray(shark.normals)

    # Flow direction of water comes from the positive z direction (hits the shark's nose)
    flow_direction = np.array(direction)
    # Normalize the flow direction (scale to 1) in case I change the direction
    flow_direction = flow_direction / np.linalg.norm(flow_direction)

    # Take dot products
    ## Note that when the dot product of two vectors = 0, the vectors are parallel. When dp = 1, they are perpendicular.
    ## At dp = 1, we would expect max drag force. At dp = 0, least drag force.
    dp = np.dot(normals, -flow_direction) # Flow vectors should be in the opposite direction of the normal vectors

    # Get the intensity of the drag force hitting the front of the shark
    drag = np.clip(dp, 0, 1)

    # Map intensity to shark
    cmap = plt.get_cmap(c)
    colors = cmap(drag)[:, :3]  # Drop alpha channel
    shark.colors = o3d.utility.Vector3dVector(colors)

    return shark, drag

