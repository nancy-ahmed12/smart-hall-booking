# Smart Hall Booking — Project Report

## Problem and model
This project schedules requests for one shared lecture hall. Each request has a start and finish time. Two requests are compatible when the later request starts at or after the earlier request finishes. The goal is to accept the largest possible number of requests without overlap.

## Algorithm
The program sorts all requests by finish time, then scans them once. It accepts the first request and each later request whose start time is at or after the finish of the last accepted request. This is the Activity Selection greedy rule from the lecture.

## Correctness idea
Choosing the request that finishes earliest is safe: replacing the first request in an optimal schedule with the earliest-finishing request cannot reduce the time available for the remaining requests. Applying the same reasoning to the remaining interval yields an optimal schedule.

## Complexity
Sorting takes O(n log n), and the scan takes O(n), so total running time is O(n log n). The program stores the sorted requests and selected schedule, using O(n) space.

## Experiment and results
For the included eight requests, the algorithm accepts four: Lecture A (08:00–10:00), Lecture C (11:00–13:00), Lecture E (13:00–15:00), and Lecture F (16:00–17:00). The selected requests do not overlap. The chart `hall_schedule.png` shows accepted bookings in green and declined requests in gray.

## Conclusion and reflection
The experiment demonstrates how a simple local rule can produce the maximum number of non-overlapping bookings. The finish-time rule is effective because it leaves as much time as possible for later requests. A next step would be to support multiple halls or assign different priorities to bookings; those changes would require a different algorithm or additional constraints.
