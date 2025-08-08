import glm
import math

class Camera:
    def __init__(self, position=glm.vec3(0.0, 0.0, 1), up=glm.vec3(0.0, 1.0, 0.0), yaw=-90.0, pitch=0.0):
        self.position = position
        self.world_up = up

        self.yaw = yaw
        self.pitch = pitch

        self.front = glm.vec3(0.0, 0.0, -1.0)
        self.right = glm.vec3()
        self.up = glm.vec3()

        self.speed = 2.5
        self.sensitivity = 0.01

        self.update_vectors()

    def get_view_matrix(self):
        return glm.lookAt(self.position, self.position + self.front, self.up)

    def process_keyboard(self, direction, delta_time):
        distance = self.speed * delta_time
        if direction == "FORWARD":
            self.position += self.front * distance
        elif direction == "BACKWARD":
            self.position -= self.front * distance
        elif direction == "LEFT":
            self.position -= self.right * distance
        elif direction == "RIGHT":
            self.position += self.right * distance

    def process_mouse_movement(self, xoffset, yoffset, constrain_pitch=True):
        xoffset *= self.sensitivity
        yoffset *= self.sensitivity

        self.yaw += xoffset
        self.pitch += yoffset

        if constrain_pitch:
            self.pitch = max(-89.0, min(89.0, self.pitch))

        self.update_vectors()

    def process_head_pose(self, xoffset, yoffset, constrain_pitch=True):
        xoffset *= self.sensitivity
        yoffset *= self.sensitivity

        self.yaw -= xoffset
        self.pitch -= yoffset

        if constrain_pitch:
            self.pitch = max(-89.0, min(89.0, self.pitch))

        self.update_vectors()

    def update_vectors(self):
        # 새로운 front 벡터 계산
        fx = math.cos(math.radians(self.yaw)) * math.cos(math.radians(self.pitch))
        fy = math.sin(math.radians(self.pitch))
        fz = math.sin(math.radians(self.yaw)) * math.cos(math.radians(self.pitch))
        self.front = glm.normalize(glm.vec3(fx, fy, fz))

        self.right = glm.normalize(glm.cross(self.front, self.world_up))
        self.up = glm.normalize(glm.cross(self.right, self.front))

