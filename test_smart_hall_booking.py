import unittest
from smart_hall_booking import Booking, select_bookings, sample_bookings


class ActivitySelectionTests(unittest.TestCase):
    def test_sample_accepts_four_non_overlapping_bookings(self):
        selected = select_bookings(sample_bookings())
        self.assertEqual([b.name for b in selected], ["Lecture A", "Lecture C", "Lecture E", "Lecture F"])

    def test_empty_list(self):
        self.assertEqual(select_bookings([]), [])

    def test_touching_intervals_are_compatible(self):
        selected = select_bookings([Booking("A", 1, 3), Booking("B", 3, 5)])
        self.assertEqual([b.name for b in selected], ["A", "B"])

    def test_result_has_no_overlaps(self):
        selected = select_bookings(sample_bookings())
        for first, second in zip(selected, selected[1:]):
            self.assertLessEqual(first.finish, second.start)


if __name__ == "__main__":
    unittest.main()
