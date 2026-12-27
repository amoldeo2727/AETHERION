import math
from .models import Planet

G = 6.67430e-11
R_GAS = 8.314462618
SIGMA = 5.670374419e-8


def surface_gravity(planet: Planet) -> float:
    return G * planet.mass_kg / planet.radius_m**2


def escape_velocity(planet: Planet) -> float:
    return math.sqrt(2 * G * planet.mass_kg / planet.radius_m)


def equilibrium_temperature(planet: Planet) -> float:
    absorbed_flux = (planet.stellar_luminosity_w * (1 - planet.albedo)
                    / (16 * math.pi * planet.orbital_distance_m**2))
    return (absorbed_flux / SIGMA) ** 0.25


def atmospheric_scale_height(planet: Planet) -> float:
    # Isothermal ideal-gas approximation.
    return (R_GAS * planet.surface_temperature_k /
            (planet.atmospheric_molar_mass_kg_mol * surface_gravity(planet)))


def planet_summary(planet: Planet) -> dict:
    return {
        "name": planet.name,
        "surface_gravity_m_s2": surface_gravity(planet),
        "escape_velocity_m_s": escape_velocity(planet),
        "equilibrium_temperature_k": equilibrium_temperature(planet),
        "atmospheric_scale_height_m": atmospheric_scale_height(planet),
    }
