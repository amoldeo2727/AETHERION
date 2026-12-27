# Project Atherion

An open-source research prototype for planetary environment modelling and settlement exploration.

**Status:** Early-stage scientific computing prototype. Outputs are simplified estimates, not validated climate predictions or engineering design data.

## Features
- Planet configuration with mass, radius, orbital distance, albedo, and atmospheric composition.
- Surface gravity, escape velocity, and approximate equilibrium temperature.
- Isothermal atmospheric scale-height estimate.
- Deterministic procedural terrain heightmaps.
- Basic resource and settlement suitability indicators.
- JSON-driven CLI and automated tests.

## Quick start
Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
atherion simulate examples/earth_like.json --output outputs/earth_like_report.json
pytest
```

## Terrain
```bash
atherion terrain --seed 42 --width 128 --height 64 --output terrain.csv
```

## Scientific limitations
Equilibrium temperature excludes greenhouse warming; scale height assumes an isothermal ideal gas; terrain is synthetic noise; settlement indicators are heuristics, not habitability assessments. See [model assumptions](docs/MODEL_ASSUMPTIONS.md).

## Roadmap
1. Unit-aware quantities and uncertainty propagation.
2. Greenhouse and radiative-transfer approximations.
3. Climate-grid simulation and seasonal forcing.
4. Hydrology, erosion, and resource distribution.
5. Interactive 3D visualization.
6. Validation against published planetary datasets.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensed; see [LICENSE](LICENSE).
