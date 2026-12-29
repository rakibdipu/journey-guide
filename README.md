<p align="center">
  <img src="assets/banner.svg" alt="JourneyGuide Banner" width="100%">
</p>

# JourneyGuide

Zero-dependency Python interactive journey guide, Haversine route optimizer, day-by-day itinerary builder, and climate-aware packing checklist generator.

> Upgraded from the original `raisavar/didactic-journey` scaffold into a real, tested Python package.

## Features

- Great-circle distance (`haversine_km`) between geographic `Waypoint` stops
- Greedy nearest-neighbor route optimization (`optimize_route`) and total distance calculation (`route_distance_km`)
- Balanced multi-day schedule partitioning (`build_daily_itinerary`)
- Climate- and duration-aware packing checklist generator (`generate_packing_list`)

## Quick Usage

```python
from journey_guide import Waypoint, build_daily_itinerary, generate_packing_list

stops = [
    Waypoint("Dhaka", 23.8103, 90.4125, hours=3.0),
    Waypoint("Cumilla", 23.4607, 91.1809, hours=2.0),
    Waypoint("Chattogram", 22.3569, 91.7832, hours=4.0),
]

for day_num, day_stops in enumerate(build_daily_itinerary(stops, max_hours_per_day=6.0), 1):
    print(f"Day {day_num}: {[s.name for s in day_stops]}")

print(generate_packing_list(days=3, climate="coastal"))
```

## Running Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
