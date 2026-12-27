import json
from pathlib import Path
from .models import Planet
from .physics import planet_summary
from .habitability import settlement_indicators


def run_simulation(planet: Planet) -> dict:
    return {
        "project": "Project Atherion",
        "model_version": "0.1.0",
        "planet": planet_summary(planet),
        "settlement_screening": settlement_indicators(planet),
        "limitations": [
            "Equilibrium temperature excludes greenhouse effects.",
            "Atmospheric scale height assumes an isothermal ideal gas.",
            "Settlement indicators are heuristic, not a habitability assessment.",
        ],
    }


def write_report(report: dict, output: str | Path) -> None:
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2), encoding="utf-8")
