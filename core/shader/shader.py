from OpenGL.GL import *
import glm

class Shader:
    def __init__(self, vertex_path, fragment_path):
        self.ID = self._create_shader_program(vertex_path, fragment_path)

    def use(self):
        glUseProgram(self.ID)

    def set_mat4(self, name, mat):
        location = glGetUniformLocation(self.ID, name)
        glUniformMatrix4fv(location, 1, GL_FALSE, glm.value_ptr(mat))

    def set_vec3(self, name, vec):
        location = glGetUniformLocation(self.ID, name)
        glUniform3f(location, vec.x, vec.y, vec.z)

    def set_float(self, name, value):
        location = glGetUniformLocation(self.ID, name)
        glUniform1f(location, value)

    def set_int(self, name, value):
        location = glGetUniformLocation(self.ID, name)
        glUniform1i(location, value)

    def _create_shader_program(self, vertex_path, fragment_path):
        # 1. 셰이더 파일 읽기
        with open(vertex_path, 'r') as vf:
            vertex_code = vf.read()
        with open(fragment_path, 'r') as ff:
            fragment_code = ff.read()

        # 2. 컴파일
        vertex_shader = self._compile_shader(vertex_code, GL_VERTEX_SHADER)
        fragment_shader = self._compile_shader(fragment_code, GL_FRAGMENT_SHADER)

        # 3. 프로그램 생성 및 링크
        shader_program = glCreateProgram()
        glAttachShader(shader_program, vertex_shader)
        glAttachShader(shader_program, fragment_shader)
        glLinkProgram(shader_program)
        self._check_link_errors(shader_program)

        # 4. 컴파일된 셰이더 삭제 (링크 후 불필요)
        glDeleteShader(vertex_shader)
        glDeleteShader(fragment_shader)

        return shader_program

    def _compile_shader(self, source, shader_type):
        shader = glCreateShader(shader_type)
        glShaderSource(shader, source)
        glCompileShader(shader)

        # 컴파일 에러 체크
        result = glGetShaderiv(shader, GL_COMPILE_STATUS)
        if not result:
            info = glGetShaderInfoLog(shader).decode()
            type_str = "VERTEX" if shader_type == GL_VERTEX_SHADER else "FRAGMENT"
            print(f"[ERROR] {type_str} SHADER COMPILE ERROR:\n{info}")
        return shader

    def _check_link_errors(self, program):
        result = glGetProgramiv(program, GL_LINK_STATUS)
        if not result:
            info = glGetProgramInfoLog(program).decode()
            print(f"[ERROR] SHADER PROGRAM LINK ERROR:\n{info}")

    def prepare_uniforms(self, camera, projection):
        pass

