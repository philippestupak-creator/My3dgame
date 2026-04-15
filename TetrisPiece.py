from OpenGL.GL import *
import numpy as np
from OpenGL.arrays import vbo
from OpenGL.GL import shaders

_shared_shader = None
_shared_uniformInvT = None
_shared_position = None
_shared_color = None
_shared_vertex_normal = None

class TetrisPiece:
    def __init__(self, color, offsets):
        global _shared_shader, _shared_uniformInvT
        global _shared_position, _shared_color, _shared_vertex_normal

        self.offsets = offsets
        c = np.asarray(color, dtype=np.float32)

        if _shared_shader is None:
            VERTEX_SHADER = shaders.compileShader("""
                uniform mat4 invT;
                attribute vec3 position;
                attribute vec3 color;
                attribute vec3 vertex_normal;
                varying vec4 vertex_color;
                void main() {
                    gl_Position = gl_ModelViewProjectionMatrix * vec4(position, 1.0);
                    vec4 light = invT * vec4(0,0,1,0);
                    float dt = dot(vertex_normal, light.xyz);
                    float mult = max(min(dt, 1.0), 0.3);
                    vertex_color = vec4(color * mult, 1.0);
                }
            """, GL_VERTEX_SHADER)

            FRAGMENT_SHADER = shaders.compileShader("""
                varying vec4 vertex_color;
                void main() {
                    gl_FragColor = vertex_color;
                }
            """, GL_FRAGMENT_SHADER)

            _shared_shader        = shaders.compileProgram(VERTEX_SHADER, FRAGMENT_SHADER)
            _shared_uniformInvT   = glGetUniformLocation(_shared_shader, "invT")
            _shared_position      = glGetAttribLocation(_shared_shader, "position")
            _shared_color         = glGetAttribLocation(_shared_shader, "color")
            _shared_vertex_normal = glGetAttribLocation(_shared_shader, "vertex_normal")

        self.shader        = _shared_shader
        self.uniformInvT   = _shared_uniformInvT
        self.position      = _shared_position
        self.color         = _shared_color
        self.vertex_normal = _shared_vertex_normal

        self.vbo = vbo.VBO(self._build_verts(c))

    def _build_verts(self, c):
        return np.float32([
            (1,-1,-1, c[0],c[1],c[2], 0,0,-1, 0,0),
            (1, 1,-1, c[0],c[1],c[2], 0,0,-1, 1,0),
            (-1,1,-1, c[0],c[1],c[2], 0,0,-1, 1,1),
            (-1,-1,-1,c[0],c[1],c[2], 0,0,-1, 0,1),

            (-1,-1,-1,c[0],c[1],c[2], -1,0,0, 0,0),
            (-1,1,-1, c[0],c[1],c[2], -1,0,0, 1,0),
            (-1,1,1,  c[0],c[1],c[2], -1,0,0, 1,1),
            (-1,-1,1, c[0],c[1],c[2], -1,0,0, 0,1),

            (-1,-1,1, c[0],c[1],c[2], 0,0,1, 0,0),
            (-1,1,1,  c[0],c[1],c[2], 0,0,1, 1,0),
            (1,1,1,   c[0],c[1],c[2], 0,0,1, 1,1),
            (1,-1,1,  c[0],c[1],c[2], 0,0,1, 0,1),

            (1,-1,1,  c[0],c[1],c[2], 1,0,0, 0,0),
            (1,1,1,   c[0],c[1],c[2], 1,0,0, 1,0),
            (1,1,-1,  c[0],c[1],c[2], 1,0,0, 1,1),
            (1,-1,-1, c[0],c[1],c[2], 1,0,0, 0,1),

            (1,1,-1,  c[0],c[1],c[2], 0,1,0, 0,0),
            (1,1,1,   c[0],c[1],c[2], 0,1,0, 1,0),
            (-1,1,1,  c[0],c[1],c[2], 0,1,0, 1,1),
            (-1,1,-1, c[0],c[1],c[2], 0,1,0, 0,1),

            (1,-1,1,  c[0],c[1],c[2], 0,-1,0, 0,0),
            (1,-1,-1, c[0],c[1],c[2], 0,-1,0, 1,0),
            (-1,-1,-1,c[0],c[1],c[2], 0,-1,0, 1,1),
            (-1,-1,1, c[0],c[1],c[2], 0,-1,0, 0,1),
        ])

    def Update(self, deltaTime):
        pass

    def _DrawBlock(self):
        shaders.glUseProgram(self.shader)
        invT = np.linalg.inv(glGetDoublev(GL_MODELVIEW_MATRIX))
        glUniformMatrix4fv(self.uniformInvT, 1, GL_FALSE,
                           np.array(invT, dtype=np.float32))
        try:
            self.vbo.bind()
            glEnableVertexAttribArray(self.position)
            glEnableVertexAttribArray(self.color)
            glEnableVertexAttribArray(self.vertex_normal)
            stride = 44
            glVertexAttribPointer(self.position,      3, GL_FLOAT, GL_FALSE, stride, self.vbo)
            glVertexAttribPointer(self.color,         3, GL_FLOAT, GL_FALSE, stride, self.vbo + 12)
            glVertexAttribPointer(self.vertex_normal, 3, GL_FLOAT, GL_FALSE, stride, self.vbo + 24)
            glDrawArrays(GL_QUADS, 0, 24)
        finally:
            self.vbo.unbind()
            glDisableVertexAttribArray(self.position)
            glDisableVertexAttribArray(self.color)
            glDisableVertexAttribArray(self.vertex_normal)
            shaders.glUseProgram(0)

    def Render(self):
        m = glGetDoublev(GL_MODELVIEW_MATRIX)
        for dx, dy in self.offsets:
            glLoadMatrixd(m)
            glTranslatef(dx, dy, 0)
            self._DrawBlock()
        glLoadMatrixd(m)