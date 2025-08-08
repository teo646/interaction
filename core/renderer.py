from OpenGL.GL import *
import glm

class Renderer:
    def __init__(self):
        glEnable(GL_DEPTH_TEST)       # 깊이 테스트 켜기
        glClearColor(1.0, 1.0, 1.0, 1.0)  # 배경색 (회색빛)
        self.render_map = {}

    def add_object(self, obj, shader):
        if shader not in self.render_map:
            self.render_map[shader] = []
        self.render_map[shader].append(obj)

    def render_scene(self, camera, projection):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        for shader in self.render_map:
            shader.prepare_uniforms(camera, projection)
            for obj in self.render_map[shader]:
                obj.draw(shader)

