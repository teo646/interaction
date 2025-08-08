import glfw
from OpenGL.GL import *

# 윈도우 객체를 저장해두기 위한 전역 변수
_window = None

def create_window(title="OpenGL Window"):
    global _window

    if not glfw.init():
        raise Exception("GLFW initialization failed")

    # OpenGL 3.3 Core Profile 사용
    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
    glfw.window_hint(glfw.OPENGL_FORWARD_COMPAT, GL_TRUE)  # macOS용

    # 모니터의 최대 해상도 가져오기
    monitor = glfw.get_primary_monitor()
    video_mode = glfw.get_video_mode(monitor)
    width, height = video_mode.size.width, video_mode.size.height

    _window = glfw.create_window(width, height, title, None, None)

    if not _window:
        glfw.terminate()
        raise Exception("GLFW window creation failed")

    glfw.make_context_current(_window)
    glfw.set_framebuffer_size_callback(_window, framebuffer_size_callback)

    return _window

def framebuffer_size_callback(window, width, height):
    glViewport(0, 0, width, height)

def should_close(window):
    return glfw.window_should_close(window)

def swap_buffers(window):
    glfw.swap_buffers(window)

def poll_events():
    glfw.poll_events()

def terminate():
    glfw.terminate()

def get_window_size():
    return glfw.get_window_size(_window)

