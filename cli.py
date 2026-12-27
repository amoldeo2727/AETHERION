import argparse
import csv
import json
import sys
from .models import Planet
from .simulation import run_simulation, write_report
from .terrain import generate_heightmap


def main():
    parser = argparse.ArgumentParser(prog="atherion")
    sub = parser.add_subparsers(dest="command", required=True)
    sim = sub.add_parser("simulate")
    sim.add_argument("config")
    sim.add_argument("--output")
    terrain = sub.add_parser("terrain")
    terrain.add_argument("--width", type=int, default=128)
    terrain.add_argument("--height", type=int, default=64)
    terrain.add_argument("--seed", type=int, default=42)
    terrain.add_argument("--output", default="terrain.csv")
    args = parser.parse_args()
    try:
        if args.command == "simulate":
            report = run_simulation(Planet.from_json(args.config))
            if args.output:
                write_report(report, args.output)
            print(json.dumps(report, indent=2))
        else:
            grid = generate_heightmap(args.width, args.height, args.seed)
            with open(args.output, "w", newline="", encoding="utf-8") as handle:
                csv.writer(handle).writerows(grid)
            print(f"Terrain written to {args.output}")
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
