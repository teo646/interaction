import glfw
from .keyboard_mouse import KeyboardMouseController
from .head_pose import HeadPoseEstimator

class InputManager:
    def __init__(self, window, camera):
        self.keyboard_mouse = KeyboardMouseController(window, camera)
        #self.head_pose = HeadPoseEstimator()
        #self.head_pose.start()

    def update(self, camera, delta_time):
        self.keyboard_mouse.process_input(delta_time)

        #yaw, pitch = self.head_pose.get_yaw_pitch()
        #camera.process_head_pose(-yaw, -pitch)

    def cleanup(self):
        pass
        #self.head_pose.stop()

