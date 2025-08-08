from OpenGL.GL import *
import numpy as np
import glm

class Grid:
    def __init__(self, size=10, step=1.0):
        self.model_trans = glm.mat4(1.0)
        self.color = glm.vec3(0.6, 0.6, 0.6)  # 회색 라인

        # 생성할 선분 리스트
        lines = []

        for i in range(-size, size + 1):
            # Z 방향 선 (x 고정)
            lines.extend([
                i * step, 0.0, -size * step,
                i * step, 0.0,  size * step,
            ])
            # X 방향 선 (z 고정)
            lines.extend([
                -size * step, 0.0, i * step,
                 size * step, 0.0, i * step,
            ])

        self.vertices = np.array(lines, dtype=np.float32)

        self.vao = glGenVertexArrays(1)
        self.vbo = glGenBuffers(1)

        glBindVertexArray(self.vao)
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.vertices, GL_STATIC_DRAW)

        glEnableVertexAttribArray(0)
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 3 * 4, ctypes.c_void_p(0))  # position only

        glBindBuffer(GL_ARRAY_BUFFER, 0)
        glBindVertexArray(0)

    def draw(self, shader):
        shader.set_mat4("model", self.model_trans)
        shader.set_vec3("objectColor", self.color)

        glBindVertexArray(self.vao)
        glDrawArrays(GL_LINES, 0, len(self.vertices) // 3)
        glBindVertexArray(0)

