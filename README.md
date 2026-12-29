<p align="center">
  <img src="assets/banner.svg" alt="JourneyGuide Banner" width="100%">
</p>

<h1 align="center">JourneyGuide</h1>

<p align="center">
  <strong>Interactive Python journey guide, Haversine route optimizer, daily itinerary builder &amp; packing checklist generator.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/Dependencies-Zero-0EA5E9" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Tests-2%2F2%20passing-10B981" alt="Tests Passing">
  <img src="https://img.shields.io/badge/License-MIT-F59E0B" alt="MIT License">
</p>

---

## Overview

**JourneyGuide** helps turn an unordered list of destinations into a realistic, distance-optimized day-by-day schedule — complete with great-circle distance math and a climate-tailored packing checklist — using only the Python standard library.

## Workflow

```mermaid
flowchart LR
    W["Waypoints\n(lat, lon, hours)"] --> OPT["optimize_route()\nHaversine Nearest-Neighbor"]
    OPT --> DAY["build_daily_itinerary()\nmax_hours_per_day"]
    DAY --> PLAN["Day-by-Day Schedule\n+ Packing List"]
```

## Features

- **Great-Circle Distance**: `haversine_km(a, b)` computes accurate kilometer distance between geographic coordinates.
- **Route Optimization**: `optimize_route()` orders stops using a greedy nearest-neighbor heuristic; `route_distance_km()` reports total trip length.
- **Balanced Daily Scheduling**: `build_daily_itinerary()` partitions stops into day plans that respect your daily hour budget.
- **Climate-Aware Packing Checklist**: `generate_packing_list(days, climate)` supports `temperate`, `tropical`, `cold`, and `coastal` trips.

## Project Structure

```text
journey-guide/
├── assets/
│   └── banner.svg             # Crisp vector hero banner
├── src/
│   └── journey_guide/
│       ├── __init__.py        # Public API exports
│       └── guide.py           # Waypoint, Haversine, optimizer & packing list
├── tests/
│   └── test_journey_guide.py  # 2 unit tests
├── pyproject.toml
└── README.md
```

## Installation

```bash
git clone https://github.com/rakibdipu/journey-guide.git
cd journey-guide
pip install -e .
```

## Quick Start

```python
from journey_guide import (
    Waypoint,
    build_daily_itinerary,
    generate_packing_list,
    route_distance_km,
)

stops = [
    Waypoint("Dhaka", 23.8103, 90.4125, hours=3.0),
    Waypoint("Chattogram", 22.3569, 91.7832, hours=4.0),
    Waypoint("Cumilla", 23.4607, 91.1809, hours=2.0),
]

days = build_daily_itinerary(stops, max_hours_per_day=6.0, optimize=True)
for idx, day_stops in enumerate(days, start=1):
    print(f"Day {idx}: {[s.name for s in day_stops]} ({route_distance_km(day_stops)} km)")

print("Pack:", generate_packing_list(days=len(days), climate="coastal"))
```

## API Reference

| Symbol | Purpose |
|---|---|
| `Waypoint` | Frozen dataclass representing a stop (`name`, `lat`, `lon`, `hours`, `category`, `tags`). |
| `haversine_km(a, b)` | Returns great-circle distance in kilometers. |
| `optimize_route(waypoints)` | Greedy nearest-neighbor stop ordering from the starting waypoint. |
| `route_distance_km(waypoints)` | Total route distance along an ordered list of stops. |
| `build_daily_itinerary(waypoints, max_hours_per_day, optimize)` | Groups stops into balanced day plans. |
| `generate_packing_list(days, climate)` | Builds a packing list tailored to duration and climate. |

## Running Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

MIT License
