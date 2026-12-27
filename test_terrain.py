import numpy as np
import pytest
from atherion.terrain import generate_heightmap


def test_shape_and_range():
    grid = generate_heightmap(32, 16, seed=7)
    assert grid.shape == (16, 32)
    assert grid.min() >= 0 and grid.max() <= 1


def test_reproducible():
    assert np.array_equal(generate_heightmap(seed=4), generate_heightmap(seed=4))


def test_invalid_dimensions():
    with pytest.raises(ValueError):
        generate_heightmap(1, 10)
