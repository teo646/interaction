from .shader import Shader
import glm
import os

class PhongShader(Shader):
    def __init__(self):
        base_dir = os.path.dirname(__file__)  # 현재 이 파일의 경로
        vert_path = os.path.join(base_dir, "./phong.vert")
        frag_path = os.path.join(base_dir, "./phong.frag")
        super().__init__(vert_path, frag_path)

    def prepare_uniforms(self, camera, projection):
        self.use()
        self.set_mat4("view", camera.get_view_matrix())
        self.set_mat4("projection", projection)
        self.set_vec3("viewPos", camera.position)
        self.set_vec3("lightPos", glm.vec3(1.2, 1.0, 2.0))
        self.set_vec3("lightColor", glm.vec3(1.0, 1.0, 1.0))
