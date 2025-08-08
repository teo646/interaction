from OpenGL.GL import *

def print_opengl_info():
    renderer = glGetString(GL_RENDERER).decode()
    vendor = glGetString(GL_VENDOR).decode()
    version = glGetString(GL_VERSION).decode()
    shading_lang_version = glGetString(GL_SHADING_LANGUAGE_VERSION).decode()

    print(f"Renderer: {renderer}")
    print(f"Vendor: {vendor}")
    print(f"OpenGL Version: {version}")
    print(f"GLSL Version: {shading_lang_version}")

print_opengl_info()
