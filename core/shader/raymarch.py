from .shader import Shader
import os
import glm

class RaymarchShader(Shader):
    def __init__(self):
        base_dir = os.path.dirname(__file__)
        vert_path = os.path.join(base_dir, "./raymarch.vert")
        frag_path = os.path.join(base_dir, "./raymarch.frag")
        super().__init__(vert_path, frag_path)

    def prepare_uniforms(self, camera, projection, inv_view, inv_projection, volume_texture_unit, time):
        self.use()
        self.set_float("uTime", time)
        self.set_mat4("invView", inv_view)
        self.set_mat4("invProjection", inv_projection)
        self.set_vec3("camPos", camera.position)
        self.set_vec3("lightDir", glm.vec3(1.0, 1.0, 0.5))  # 기본 빛 방향
        self.set_int("volumeTex", volume_texture_unit)

