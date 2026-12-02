# Smart Hall Booking

A beginner project based on the Activity Selection greedy algorithm. Given requests for one lecture hall, the program selects the maximum number of non-overlapping bookings by repeatedly choosing the request that finishes earliest.

## Run

Install the chart library once:

```bash
python -m pip install matplotlib
```

Run the program:

```bash
python smart_hall_booking.py
```

It prints accepted and declined bookings and creates `hall_schedule.png`. Green bars are accepted; gray bars are declined. Times are shown from 08:00.

## Tests

```bash
python -m unittest test_smart_hall_booking.py
```

## Complexity

Sorting n bookings takes O(n log n). The greedy scan takes O(n), so total running time is O(n log n). The algorithm uses O(n) space for the sorted and selected lists.
