from core import window
from core.input.input_manager import InputManager
from objects.cube import Cube
from objects.particle import Particle, Field
from objects.grid import Grid
from core.camera import Camera
from core.shader.phong import PhongShader
from core.shader.basic import BasicShader
from core.renderer import Renderer
import glm
import time
import random

def main():
    win = window.create_window()
    camera = Camera(position=glm.vec3(0.0, 0.0, 15))

    phong_shader = PhongShader()
    basic_shader = BasicShader()

    renderer = Renderer()

    #cube = Cube()
    field = Field(0.5)
    particles = []
    for i in range(2000):
        position = (random.uniform(-3, 3), random.uniform(-3, 3))
        velocity = (random.uniform(-0.05, 0.05), random.uniform(-0.05, 0.05))
        radius = random.uniform(0, 0.15)
        color = (random.random(), random.random(), random.random())
        particle = Particle(position = position, velocity = velocity, radius = radius, color = color)
        particles.append(particle)
        renderer.add_object(particle, phong_shader)
        particle.add_to_field(field)
    #grid = Grid()
    #renderer.add_object(grid, basic_shader)

    input_manager = InputManager(win, camera)

    last_time = time.time()
    while not window.should_close(win):
        window.poll_events()

        # delta time 계산
        current_time = time.time()
        delta_time = current_time - last_time
        last_time = current_time

        input_manager.update(camera, delta_time)

        field.reset()
        for particle in particles:
            particle.add_to_field(field)

        for particle in particles:
            particle.move(delta_time)
            particle.process_collision(field)
        
        # projection 생성
        width, height = window.get_window_size()
        projection = glm.perspective(glm.radians(45.0), width/height, 0.1, 100.0)

        # 렌더링
        renderer.render_scene(camera, projection)

        window.swap_buffers(win)

    window.terminate()

if __name__ == "__main__":
    main()
