"""Geographic distance calculation, route ordering, and itinerary builder."""

from __future__ import annotations

import math
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Waypoint:
    """Geographic stop with coordinates and estimated visit duration."""

    name: str
    lat: float
    lon: float
    hours: float = 2.0
    category: str = "sightseeing"
    tags: tuple[str, ...] = field(default_factory=tuple)


def haversine_km(a: Waypoint, b: Waypoint) -> float:
    """Compute great-circle distance in kilometers between two waypoints."""
    r = 6371.0
    lat1, lat2 = math.radians(a.lat), math.radians(b.lat)
    dlat = math.radians(b.lat - a.lat)
    dlon = math.radians(b.lon - a.lon)
    h = (
        math.sin(dlat / 2.0) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2.0) ** 2
    )
    return 2.0 * r * math.asin(math.sqrt(h))


def optimize_route(waypoints: list[Waypoint]) -> list[Waypoint]:
    """Order stops using a greedy nearest-neighbor heuristic from the first stop."""
    if len(waypoints) <= 2:
        return list(waypoints)
    remaining = list(waypoints[1:])
    ordered = [waypoints[0]]
    while remaining:
        current = ordered[-1]
        nearest_idx = min(
            range(len(remaining)),
            key=lambda i: haversine_km(current, remaining[i]),
        )
        ordered.append(remaining.pop(nearest_idx))
    return ordered


def route_distance_km(waypoints: list[Waypoint]) -> float:
    """Total path distance in kilometers along an ordered list of waypoints."""
    if len(waypoints) < 2:
        return 0.0
    return round(
        sum(haversine_km(waypoints[i], waypoints[i + 1]) for i in range(len(waypoints) - 1)),
        2,
    )


def build_daily_itinerary(
    waypoints: list[Waypoint],
    max_hours_per_day: float = 7.0,
    optimize: bool = True,
) -> list[list[Waypoint]]:
    """Partition waypoints into balanced day plans respecting `max_hours_per_day`."""
    stops = optimize_route(waypoints) if optimize else list(waypoints)
    days: list[list[Waypoint]] = []
    current_day: list[Waypoint] = []
    hours_used = 0.0

    for stop in stops:
        if current_day and (hours_used + stop.hours) > max_hours_per_day:
            days.append(current_day)
            current_day = [stop]
            hours_used = stop.hours
        else:
            current_day.append(stop)
            hours_used += stop.hours

    if current_day:
        days.append(current_day)
    return days


def generate_packing_list(days: int, climate: str = "temperate") -> list[str]:
    """Generate a concise packing checklist tailored to trip duration and climate."""
    essentials = [
        "Passport / National ID",
        "Phone charger & power bank",
        "Reusable water bottle",
        "First-aid basics & personal meds",
        f"{max(1, days)}x underwear & socks",
        f"{max(1, min(days, 7))}x casual outfits",
    ]
    climate_key = climate.strip().lower()
    if climate_key == "tropical":
        essentials.extend(["Sunscreen (SPF 50+)", "Sunglasses", "Light rain jacket", "Insect repellent"])
    elif climate_key == "cold":
        essentials.extend(["Insulated winter jacket", "Thermal base layers", "Beanie & gloves", "Warm boots"])
    elif climate_key == "coastal":
        essentials.extend(["Swimwear", "Quick-dry towel", "Sandals / flip-flops", "Sunscreen"])
    else:
        essentials.extend(["Light jacket / hoodie", "Comfortable walking shoes", "Compact umbrella"])
    return essentials
