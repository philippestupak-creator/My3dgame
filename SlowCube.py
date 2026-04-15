
from OpenGL.GL import *
import numpy as np
import math

_lightVector = np.asarray([0, 0, 1], dtype=np.float32)

class SlowCube:
    def __init__(self):
        self.verts = np.asarray([(1, -1, -1),
                                 (1, 1, -1),
                                 (-1, 1, -1),
                                 (-1, -1, -1),
                                 (1, -1, 1),
                                 (1, 1, 1),
                                 (-1, -1, 1),
                                 (-1, 1, 1)], dtype=np.float32)
        
        self.surfaces = np.asarray([(0, 1, 2, 3),
                                 (3, 2, 7, 6),
                                 (6, 7, 5, 4),
                                 (4, 5, 1, 0),
                                 (1, 5, 7, 2),
                                 (4, 0, 3, 6)], dtype=np.uint32)

        self.normals = np.asarray([(0, 0, -1),
                                 (-1, 0, 0),
                                 (0, 0, 1),
                                 (0, 0, 0),
                                 (1, 1, 0),
                                 (0, -1, 0)], dtype=np.float32)
        
        self.color = np.asarray([0, 0, 1], dtype=np.float32)

        self.ang = 0.0
        self.axis = (3,1,1)

    def Update(self, deltaTime):
        self.ang += deltaTime * 50.0

    def _DrawBlock(self):
        invT = np.linalg.inv(np.transpose(glGetDoublev(GL_MODELVIEW_MATRIX)))
        glBegin(GL_QUADS)
        for n, surface in enumerate(self.surfaces):
            for vertex in surface:
                #calculate transofrmed noral for lighting
                norm = np.append(self.normals[n], 0)
                modelNorm = np.matmul(norm, invT)
                modelNorm = np.delete(modelNorm, 3)
                modelNorm /= np.linalg.norm(modelNorm)

                #Simple diffuse lighting
                dotP = np.dot(modelNorm, _lightVector)
                mult = max(min(dotP, 1.0), 0.0)
                
                glColor3fv(self.color * mult)
                glVertex3fv(self.verts[vertex])
        glEnd()

    def Render(self):
        m = glGetDoublev(GL_MODELVIEW_MATRIX)

        #glRotatef(self.ang, *self.axis) # * means expanding
        self._DrawBlock()

        glLoadMatrixf(m)