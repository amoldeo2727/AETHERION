from dataclasses import dataclass
import json
from pathlib import Path


@dataclass(frozen=True)
class Planet:
    name: str
    mass_kg: float
    radius_m: float
    orbital_distance_m: float
    albedo: float = 0.3
    stellar_luminosity_w: float = 3.828e26
    atmospheric_molar_mass_kg_mol: float = 0.02897
    surface_temperature_k: float = 288.0
    atmospheric_pressure_pa: float = 101325.0

    def __post_init__(self):
        for field in ("mass_kg", "radius_m", "orbital_distance_m",
                      "stellar_luminosity_w", "atmospheric_molar_mass_kg_mol",
                      "surface_temperature_k", "atmospheric_pressure_pa"):
            if getattr(self, field) <= 0:
                raise ValueError(f"{field} must be positive")
        if not 0 <= self.albedo <= 1:
            raise ValueError("albedo must be between 0 and 1")

    @classmethod
    def from_json(cls, path: str | Path) -> "Planet":
        return cls(**json.loads(Path(path).read_text(encoding="utf-8")))
