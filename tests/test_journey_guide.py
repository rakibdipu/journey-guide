import unittest

from journey_guide import (
    Waypoint,
    build_daily_itinerary,
    generate_packing_list,
    haversine_km,
    optimize_route,
    route_distance_km,
)


class TestJourneyGuide(unittest.TestCase):
    def test_haversine_and_route_optimization(self) -> None:
        dhaka = Waypoint("Dhaka", 23.8103, 90.4125, hours=3.0)
        sylhet = Waypoint("Sylhet", 24.8949, 91.8687, hours=3.0)
        chattogram = Waypoint("Chattogram", 22.3569, 91.7832, hours=4.0)
        comilla = Waypoint("Cumilla", 23.4607, 91.1809, hours=2.0)

        self.assertGreater(haversine_km(dhaka, chattogram), 200.0)
        unoptimized = [dhaka, chattogram, sylhet, comilla]
        optimized = optimize_route(unoptimized)
        self.assertEqual(optimized[0].name, "Dhaka")
        self.assertEqual(optimized[1].name, "Cumilla")
        self.assertLessEqual(route_distance_km(optimized), route_distance_km(unoptimized))

    def test_daily_itinerary_and_packing(self) -> None:
        stops = [
            Waypoint("A", 23.8, 90.4, hours=4.0),
            Waypoint("B", 23.85, 90.42, hours=4.0),
            Waypoint("C", 23.9, 90.45, hours=3.0),
        ]
        days = build_daily_itinerary(stops, max_hours_per_day=7.0)
        self.assertEqual(len(days), 2)
        self.assertIn("Sunscreen (SPF 50+)", generate_packing_list(3, climate="tropical"))
        self.assertIn("Insulated winter jacket", generate_packing_list(5, climate="cold"))


if __name__ == "__main__":
    unittest.main()
