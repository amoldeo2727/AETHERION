from .models import Planet
from .physics import surface_gravity, equilibrium_temperature


def settlement_indicators(planet: Planet) -> dict:
    gravity, temp = surface_gravity(planet), equilibrium_temperature(planet)
    return {
        "gravity_within_0.5_to_1.5_earth_g": 0.5 * 9.80665 <= gravity <= 1.5 * 9.80665,
        "equilibrium_temp_180_to_330_k": 180 <= temp <= 330,
        "surface_pressure_pa": planet.atmospheric_pressure_pa,
        "note": "Heuristic only; no radiation, chemistry, hydrology, or biology model.",
    }
