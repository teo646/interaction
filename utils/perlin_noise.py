# core/noise.py

import numpy as np
from noise import pnoise3  # noise 라이브러리 필요 (pip install noise)

def generate_3d_perlin_noise(size=64, scale=10.0):
    data = np.zeros((size, size, size), dtype=np.float32)
    for x in range(size):
        for y in range(size):
            for z in range(size):
                nx, ny, nz = x / size, y / size, z / size
                # Perlin noise 값은 -1 ~ 1, 0~1로 정규화
                value = pnoise3(nx * scale, ny * scale, nz * scale)
                data[x, y, z] = (value + 1) * 0.5
    return data

