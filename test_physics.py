import pytest
from atherion.models import Planet
from atherion.physics import surface_gravity, escape_velocity, equilibrium_temperature, atmospheric_scale_height


@pytest.fixture
def earth():
    return Planet("Earth", 5.9722e24, 6.371e6, 1.495978707e11,
                  albedo=0.3, surface_temperature_k=288)


def test_earth_gravity(earth):
    assert surface_gravity(earth) == pytest.approx(9.8, rel=0.02)


def test_escape_velocity(earth):
    assert escape_velocity(earth) == pytest.approx(11186, rel=0.02)


def test_equilibrium_temperature(earth):
    assert equilibrium_temperature(earth) == pytest.approx(255, rel=0.03)


def test_scale_height_positive(earth):
    assert atmospheric_scale_height(earth) > 0


def test_invalid_albedo():
    with pytest.raises(ValueError):
        Planet("Bad", 1, 1, 1, albedo=1.5)
