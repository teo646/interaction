from OpenGL.GL import *
import numpy as np

class Texture3D:
    def __init__(self, data: np.ndarray):
        """
        data: 3D numpy array (float32), shape = (size, size, size), values [0,1]
        """
        assert len(data.shape) == 3, "data must be 3D numpy array"
        assert data.dtype == np.float32, "data dtype must be float32"

        self.size = data.shape[0]
        self.texture_id = glGenTextures(1)

        glBindTexture(GL_TEXTURE_3D, self.texture_id)

        # 텍스처 필터링 및 래핑 설정
        glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE)
        glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE)
        glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_WRAP_R, GL_CLAMP_TO_EDGE)

        # 3D 텍스처 데이터 업로드
        glTexImage3D(GL_TEXTURE_3D, 0, GL_RED, self.size, self.size, self.size,
                     0, GL_RED, GL_FLOAT, data)

        glBindTexture(GL_TEXTURE_3D, 0)

    def bind(self, unit=0):
        """
        텍스처 유닛에 바인딩
        """
        glActiveTexture(GL_TEXTURE0 + unit)
        glBindTexture(GL_TEXTURE_3D, self.texture_id)

    def unbind(self):
        glBindTexture(GL_TEXTURE_3D, 0)

