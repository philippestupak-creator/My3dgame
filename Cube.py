
from OpenGL.GL import *
import numpy as np
import math

from OpenGL.arrays import vbo
from openGL.GL import shaders

class Cube:
    def __init__(self):
        color = np.asarray([0,0,1], dtype=np.float32)

                # 3 positions, 3 colors, 3 normals, 2 UVs
        _verts = np.float32([(1, -1, -1, color[0], color[1], color[2], 0, 0, -1, 0, 0),
                    (1, 1, -1, color[0], color[1], color[2], 0, 0, -1, 1, 0),
                    (-1, 1, -1, color[0], color[1], color[2], 0, 0, -1, 1, 1),
                    (-1, -1, -1, color[0], color[1], color[2], 0, 0, -1, 0, 1),

                    (-1, -1, -1, color[0], color[1], color[2], -1, 0, 0, 0, 0),
                    (-1, 1, -1, color[0], color[1], color[2], -1, 0, 0, 1, 0),
                    (-1, 1, 1, color[0], color[1], color[2], -1, 0, 0, 1, 1),
                    (-1, -1, 1, color[0], color[1], color[2], -1, 0, 0, 0, 1),

                    (-1, -1, 1, color[0], color[1], color[2], 0, 0, 1, 0, 0),
                    (-1, 1, 1, color[0], color[1], color[2], 0, 0, 1, 1, 0),
                    (1, 1, 1, color[0], color[1], color[2], 0, 0, 1, 1, 1),
                    (1, -1, 1, color[0], color[1], color[2], 0, 0, 1, 0, 1),
                                  
                    (1, -1, 1, color[0], color[1], color[2], 1, 0, 0, 0, 0),
                    (1, 1, 1, color[0], color[1], color[2], 1, 0, 0, 1, 0),
                    (1, 1, -1, color[0], color[1], color[2], 1, 0, 0, 1, 1),
                    (1, -1, -1, color[0], color[1], color[2], 1, 0, 0, 0, 1),
                                  
                    (1, 1, -1, color[0], color[1], color[2], 0, 1, 0, 0, 0),
                    (1, 1, 1, color[0], color[1], color[2], 0, 1, 0, 1, 0),
                    (-1, 1, 1, color[0], color[1], color[2], 0, 1, 0, 1, 1),
                    (-1, 1, -1, color[0], color[1], color[2], 0, 1, 0, 0, 1),
                                  
                    (1, -1, 1, color[0], color[1], color[2], 0, -1, 0, 0, 0),
                    (1, -1, -1, color[0], color[1], color[2], 0, -1, 0, 1, 0),
                    (-1, -1, -1, color[0], color[1], color[2], 0, -1, 0, 1, 1),
                    (-1, -1, 1, color[0], color[1], color[2], 0, -1, 0, 0, 1)
                    ])
            
        self.ang = 0
        self.axis = (1,0,0)

        self.VERTEX_SHADER = shaders.compileShader( \
        """
            uniform mat4 invT;
            attribute vec3 position;
            attribute vec3 color;
            attribute vec3 vertex_normal;
            varying vec4 vertex_color;

            void main()
            {
                gl_Position = gl_ModelViewProjectionMatrix * vec4(position, 1.0);
                vec4 light = invT * vec4(0,0,1,0);
                float dt = dot(vertex_normal, light.xyz);
                float mult = max(min(dt, 1.0), 0.0);
                vertex_color = vec4(color * mult, 1.0);
                
            }
        """, GL_VERTEX_SHADER)

        self.FRAGMENT_SHADER = shader.compileShader( \
        """
            varying vec4 vertex_color;

            void main(
            {
                gl_FragColor = vertex_color;
            }
        """, GL_FRAGMENT_SHADER)

        self.shader = shaders.compileProgram(self.VERTEX_SHADER, self.FRAGMENT_SHADER)
        self.vbo = vbo.VBO(_verts)

        self.uniforminvT = glGetUniformLocation(self.shader, "invT")
        self.position = glGetAttribLocation(self.shader, "position")
        self.color = glGetAttribLocation(self.shader, "color")
        self.vertex_normal = glGetAttribLocation(self.shader, "vertex_normal")

    def Update(self, deltaTime):
        pass

    def _DrawBlock(self):
        shaders.glUseProgam(self.shader)
        invT = np.linalg.inv(glGetDouble(GL_MODELVIEW_MATRIX))
        glGetUniformMatrix4fv(self.uniformInv, 1, GL_FALSE, invT)
        try:
            self.vbo.bind()
            glEnableVertexAttribArray(self.position)
            glEnableVertexAttribArray(self.color)
            glEnableVertexAttribArray(self.vertex_normal)
            stride = 44
            glVerexAttribPointer(self.position, 3, GL_FLOAT, GL_FALSE, stride, self.vbo)
            glVerexAttribPointer(self.color, 3, GL_FLOAT, GL_FALSE, stride, self.vbo + 12)
            glVerexAttribPointer(self.vertex_normal, 3, GL_FLOAT, GL_FALSE, stride, self.vbo + 24)
            glDrawArrays(GL_QUADS, 0, 24)
        finally:
            self.vbo.unbind()
            glDisableVertexAttribArray(self.position)
            glDisableVertexAttribArray(self.color)
            glDisableVertexAttribArray(self.vertex_normal)
            shaders.glUseProgram(0)
            
        
    def Render(self):
        m = glGetDouble(GL_MODELVIEW_MATRIX)


        self._DrawBlock()

        glLoadMatrix(m)