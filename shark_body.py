#!/usr/bin/env python
# coding: utf-8

# # Make Shark Body

# In[12]:


# Import open3d and nunmpy
import numpy as np
import open3d as o3d


# In[13]:


def body_fun(length_scale=3.5, x_scale=0.55, y_scale=0.65, sharp_front=0.2, sharp_back=0.5):
    # Make a dummy shark (fusiform model)

    #### Parameters:
    ## length_scale: Lengthens body longer/shorter (scales z values)
    ## x_scale: Flattens body fatter/skinnier (scales x values)
    ## y_scale: Flattens body taller/shorter (scales y values)
    ## sharp_front: Scales sharpness of snout
    ## sharp_back: Scales sharpness of peduncle (tail stalk)

    # Fusiform shape by starting w/ sphere and tapering ends
    ### Info: https://www.open3d.org/docs/latest/python_api/open3d.geometry.TriangleMesh.html
    shark = o3d.geometry.TriangleMesh.create_sphere(radius=1.0, resolution=60) # sphere; z ranges -1 to 1
    vertices = np.asarray(shark.vertices) # put the vertices of the shark into an array, float64

    # Take the z vertices
    z = vertices[:,2] # x:0, y:1, z:2

    # Move the peak position away from center (because the shark's form is not symmetric)
    peak = 0.3 # position z=0.3
    distance = np.where( # elongate the tail with numpy's built-in if-else statement for full arrays
    z > peak,
    (z - peak)/(1.0 - peak), #if z is greater (more front) than peak, distance is +difference/.7
    (peak - z)/(1.0 + peak), # if z is less (back) than peak, distance is +difference/1.3
    )
    ### Credit: I worked through the distance portion (particularly the two outputs)
    ### on google AI. It's just normalizing the sides into a percentage of how close
    ### the vertex is to its end—they need to equal 1 because 1 is the end point
    ### which they are tapering to.

    # Combine the two sharpness into one array. 
    sharpness = np.where(z > peak, sharp_front, sharp_back) # Tip sharpness (higher value -> more sharp)

    # Round the Snout and Tail and Taper
    ### np.power raises elements of an array to the power of elements of the second array.
    ### Info: https://www.geeksforgeeks.org/python/numpy-power-python/
    snout_taper = np.sqrt(np.clip(1.0 - distance**2, 0, 1))
    tail_taper = np.power(np.clip(1.0 - distance, 0, 1), 1.6)
    taper = np.power(np.clip(1.0-distance, 0, 1), sharpness)

    # Make an S-curve (upturned snout, downturned tail
    upturn = 0.35 * np.power(np.clip(z, 0, 1), 2.5) # np.power() on +z values
    downturn = -0.35 * np.power(np.clip(z, 0, 1), 2.0) # gentler slope

    # Flatten out
    vertices[:,0] = vertices[:,0]*taper*x_scale
    vertices[:,1] = vertices[:,1]*taper*y_scale

    ## Transform the vertices to an s-shape (and scale length)
    vertices[:,1] = vertices[:,1] + upturn + downturn
    vertices[:,2] = vertices[:,2]*length_scale

    # Update the vertices of the shark
    ### o3d.utility.Vector3dVector() converts an array to vectors (which open3d likes)
    shark.vertices = o3d.utility.Vector3dVector(vertices)

    return shark

