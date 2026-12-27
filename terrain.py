import numpy as np


def generate_heightmap(width: int = 128, height: int = 64, seed: int = 42) -> np.ndarray:
    if width < 2 or height < 2:
        raise ValueError("width and height must both be at least 2")
    rng = np.random.default_rng(seed)
    ch, cw = max(2, height // 8), max(2, width // 8)
    coarse = rng.random((ch, cw))
    y, x = np.linspace(0, ch - 1, height), np.linspace(0, cw - 1, width)
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    x1, y1 = np.minimum(x0 + 1, cw - 1), np.minimum(y0 + 1, ch - 1)
    fx, fy = x - x0, y - y0
    top = coarse[y0[:, None], x0[None, :]] * (1-fx)[None, :] + coarse[y0[:, None], x1[None, :]] * fx[None, :]
    bottom = coarse[y1[:, None], x0[None, :]] * (1-fx)[None, :] + coarse[y1[:, None], x1[None, :]] * fx[None, :]
    field = top * (1-fy)[:, None] + bottom * fy[:, None]
    field += rng.normal(0, 0.035, size=(height, width))
    field -= field.min()
    return field / field.max()
