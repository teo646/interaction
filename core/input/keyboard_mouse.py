import glfw
import os
import sys

class KeyboardMouseController:
    def __init__(self, window, camera):
        self.window = window
        self.camera = camera

        width, height = glfw.get_window_size(window)
        self.last_x = width / 2
        self.last_y = height / 2
        self.first_mouse = True

        glfw.set_input_mode(window, glfw.CURSOR, glfw.CURSOR_DISABLED)
        glfw.set_cursor_pos_callback(window, self.mouse_callback)
        glfw.set_key_callback(window, self.key_callback)

    def key_callback(self, window, key, scancode, action, mods):
        if key == glfw.KEY_ESCAPE and action == glfw.PRESS:
            glfw.set_window_should_close(window, True)

    def mouse_callback(self, window, xpos, ypos):
        if self.first_mouse:
            self.last_x = xpos
            self.last_y = ypos
            self.first_mouse = False

        xoffset = xpos - self.last_x
        yoffset = self.last_y - ypos

        self.last_x = xpos
        self.last_y = ypos

        self.camera.process_mouse_movement(xoffset, yoffset)

    def process_input(self, delta_time):
        if glfw.get_key(self.window, glfw.KEY_R) == glfw.PRESS:        
            print("reset called")
            glfw.terminate()
            os.execv(sys.executable, [sys.executable] + sys.argv)

        if glfw.get_key(self.window, glfw.KEY_W) == glfw.PRESS:
            self.camera.process_keyboard("FORWARD", delta_time)
        if glfw.get_key(self.window, glfw.KEY_S) == glfw.PRESS:
            self.camera.process_keyboard("BACKWARD", delta_time)
        if glfw.get_key(self.window, glfw.KEY_A) == glfw.PRESS:
            self.camera.process_keyboard("LEFT", delta_time)
        if glfw.get_key(self.window, glfw.KEY_D) == glfw.PRESS:
            self.camera.process_keyboard("RIGHT", delta_time)

