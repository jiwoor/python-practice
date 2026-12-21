# RubiksCube
import numpy as np

# adjacent_sides = {
#     0: ([1,2,3,4], 0, slice(None))
#     1: ([0,2,3,5], )
# }

def setup(n):
    cube = np.zeros((6, n, n))
    for i in range(6):
        cube[i, :, :] = i
    return cube # T F L R B D

def rotate_face(cube, face):
    cube[face] = np.rot90(cube[face], k=-1)
    valid_faces = list({len(cube)} - {face, len(cube) - face})
    cube[valid_faces, face, :]

nd = 3
cube = setup(nd)

rotate_face(cube, 0)