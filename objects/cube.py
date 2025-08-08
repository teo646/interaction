from OpenGL.GL import *
import numpy as np
import glm

class Cube:
    def __init__(self):
        self.vertices = np.array([
            # positions        # normals
            -0.5, -0.5, -0.5,   0.0,  0.0, -1.0,
             0.5, -0.5, -0.5,   0.0,  0.0, -1.0,
             0.5,  0.5, -0.5,   0.0,  0.0, -1.0,
             0.5,  0.5, -0.5,   0.0,  0.0, -1.0,
            -0.5,  0.5, -0.5,   0.0,  0.0, -1.0,
            -0.5, -0.5, -0.5,   0.0,  0.0, -1.0,

            -0.5, -0.5,  0.5,   0.0,  0.0, 1.0,
             0.5, -0.5,  0.5,   0.0,  0.0, 1.0,
             0.5,  0.5,  0.5,   0.0,  0.0, 1.0,
             0.5,  0.5,  0.5,   0.0,  0.0, 1.0,
            -0.5,  0.5,  0.5,   0.0,  0.0, 1.0,
            -0.5, -0.5,  0.5,   0.0,  0.0, 1.0,

            -0.5,  0.5,  0.5,  -1.0,  0.0,  0.0,
            -0.5,  0.5, -0.5,  -1.0,  0.0,  0.0,
            -0.5, -0.5, -0.5,  -1.0,  0.0,  0.0,
            -0.5, -0.5, -0.5,  -1.0,  0.0,  0.0,
            -0.5, -0.5,  0.5,  -1.0,  0.0,  0.0,
            -0.5,  0.5,  0.5,  -1.0,  0.0,  0.0,

             0.5,  0.5,  0.5,   1.0,  0.0,  0.0,
             0.5,  0.5, -0.5,   1.0,  0.0,  0.0,
             0.5, -0.5, -0.5,   1.0,  0.0,  0.0,
             0.5, -0.5, -0.5,   1.0,  0.0,  0.0,
             0.5, -0.5,  0.5,   1.0,  0.0,  0.0,
             0.5,  0.5,  0.5,   1.0,  0.0,  0.0,

            -0.5, -0.5, -0.5,   0.0, -1.0,  0.0,
             0.5, -0.5, -0.5,   0.0, -1.0,  0.0,
             0.5, -0.5,  0.5,   0.0, -1.0,  0.0,
             0.5, -0.5,  0.5,   0.0, -1.0,  0.0,
            -0.5, -0.5,  0.5,   0.0, -1.0,  0.0,
            -0.5, -0.5, -0.5,   0.0, -1.0,  0.0,

            -0.5,  0.5, -0.5,   0.0,  1.0,  0.0,
             0.5,  0.5, -0.5,   0.0,  1.0,  0.0,
             0.5,  0.5,  0.5,   0.0,  1.0,  0.0,
             0.5,  0.5,  0.5,   0.0,  1.0,  0.0,
            -0.5,  0.5,  0.5,   0.0,  1.0,  0.0,
            -0.5,  0.5, -0.5,   0.0,  1.0,  0.0,
        ], dtype=np.float32)

        self.model_trans = glm.mat4(1.0)
        self.color = glm.vec3(1.0, 0.5, 0.31)
        self.vao = glGenVertexArrays(1)
        self.vbo = glGenBuffers(1)

        glBindVertexArray(self.vao)

        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.vertices, GL_STATIC_DRAW)

        glEnableVertexAttribArray(0)
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 6 * 4, ctypes.c_void_p(0))

        glEnableVertexAttribArray(1)
        glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 6 * 4, ctypes.c_void_p(12))  # normal

        glBindBuffer(GL_ARRAY_BUFFER, 0)
        glBindVertexArray(0)

    def draw(self, shader):

        shader.set_mat4("model", self.model_trans)
        shader.set_vec3("objectColor", self.color)


        glBindVertexArray(self.vao)
        glDrawArrays(GL_TRIANGLES, 0, 36)
        glBindVertexArray(0)

