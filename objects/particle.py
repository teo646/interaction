from OpenGL.GL import *
import numpy as np
import glm

class Field:
    def __init__(self, unit):
        self.unit = unit
        self.grid = {}

    def reset(self):
        self.grid = {}

def generate_circle_vertices(num_segments=32):
    vertices = [0.0, 0.0]  # 중심
    for i in range(num_segments + 1):
        angle = 2 * np.pi * i / num_segments
        x = np.cos(angle)
        y = np.sin(angle)
        vertices.extend([x, y])
    return np.array(vertices, dtype=np.float32)

class CircleRenderer:
    def __init__(self, num_segments=32):
        self.num_segments = num_segments
        self.vertices = generate_circle_vertices(self.num_segments)

        self.vao = glGenVertexArrays(1)
        self.vbo = glGenBuffers(1)

        glBindVertexArray(self.vao)
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.vertices, GL_STATIC_DRAW)

        glEnableVertexAttribArray(0)
        glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, 2 * 4, ctypes.c_void_p(0))

        glBindBuffer(GL_ARRAY_BUFFER, 0)
        glBindVertexArray(0)

    def draw(self, particle, shader):
        model = glm.mat4(1.0)
        model = glm.translate(model, glm.vec3(*particle.position, 0.0))
        model = glm.scale(model, glm.vec3(particle.radius, particle.radius, 1.0))

        shader.set_mat4("model", model)
        shader.set_vec3("objectColor", glm.vec3(*particle.color))

        glBindVertexArray(self.vao)
        glDrawArrays(GL_TRIANGLE_FAN, 0, self.num_segments + 2)
        glBindVertexArray(0)

class Particle:
    renderer = None

    def __init__(self, position = (0, 0), velocity = (0, 0), radius = 0.1, color = (0, 0, 0)):
        self.position = np.array(position, dtype=np.float32)
        self.velocity = np.array(velocity, dtype=np.float32)
        self.radius = np.float32(radius)
        self.color = np.array(color, dtype=np.float32)
        self.active = True
        if(not self.renderer):
            Particle.renderer = CircleRenderer()            

    #unit for the velocity is m/s and time is s.
    def move(self, delta_time):
        if(self.active):
            self.position += self.velocity * delta_time
    
    def get_close_particles(self, field):
        close_particles = set()

        min_x = int((self.position[0] - self.radius) // field.unit)
        max_x = int((self.position[0] + self.radius) // field.unit)
        min_y = int((self.position[1] - self.radius) // field.unit)
        max_y = int((self.position[1] + self.radius) // field.unit)

        for i in range(min_x, max_x + 1):
            for j in range(min_y, max_y + 1):
                cell = (i, j)
                if cell in field.grid:
                    for particle in field.grid[cell]:
                        if particle is not self:
                            close_particles.add(particle)

        return close_particles
            
    def is_colliding(self, particle):
        distance = np.linalg.norm(self.position - particle.position)
        return distance <= self.radius + particle.radius
    
    def collide(self, other):
        if not self.is_colliding(other):
            return

        # 방향 벡터 계산
        direction = self.position - other.position
        distance = np.linalg.norm(direction)

        if distance == 0:
            # 두 입자가 같은 위치에 있을 경우 방향 임의로 설정
            direction = np.random.randn(*self.position.shape)
            distance = np.linalg.norm(direction)

        normal = direction / distance

        # 상대 속도
        relative_velocity = self.velocity - other.velocity
        velocity_along_normal = np.dot(relative_velocity, normal)

        # 입자들이 멀어지는 중이라면 반응 없음
        if velocity_along_normal > 0:
            return

        # 단순 탄성 충돌: 질량 같다고 가정
        impulse = - velocity_along_normal * normal
        if(self.radius > other.radius):
            self.velocity += impulse
        
        other.velocity -= impulse

    def process_collision(self, field):
        if self.active:
            close_particles = self.get_close_particles(field)
            for particle in close_particles:
                self.collide(particle)

    def draw(self, shader):
        if Particle.renderer is not None:
            Particle.renderer.draw(self, shader)
        else:
            raise RuntimeError("Particle.renderer is not set!")

    def add_to_field(self, field):
        if not self.active:
            return

        min_x = int((self.position[0] - self.radius) // field.unit)
        max_x = int((self.position[0] + self.radius) // field.unit)
        min_y = int((self.position[1] - self.radius) // field.unit)
        max_y = int((self.position[1] + self.radius) // field.unit)

        for i in range(min_x, max_x + 1):
            for j in range(min_y, max_y + 1):
                cell = (i, j)
                if cell not in field.grid:
                    field.grid[cell] = []
                field.grid[cell].append(self)

