from .shader import Shader
import os

class BasicShader(Shader):
    def __init__(self):
        base_dir = os.path.dirname(__file__)  # 현재 파일 경로
        vert_path = os.path.join(base_dir, "./basic.vert")
        frag_path = os.path.join(base_dir, "./basic.frag")
        super().__init__(vert_path, frag_path)

    def prepare_uniforms(self, camera, projection):
        self.use()
        self.set_mat4("view", camera.get_view_matrix())
        self.set_mat4("projection", projection)

