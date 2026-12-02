from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Booking:
    name: str
    start: int
    finish: int


def select_bookings(bookings):
    """Select a maximum-size compatible set using earliest-finish greedy rule."""
    ordered = sorted(bookings, key=lambda item: (item.finish, item.start, item.name))
    selected = []
    last_finish = None

    for booking in ordered:
        if last_finish is None or booking.start >= last_finish:
            selected.append(booking)
            last_finish = booking.finish

    return selected


def sample_bookings():
    # Times are hours from 08:00. The data is chosen to demonstrate the rule.
    return [
        Booking("Lecture A", 0, 2),
        Booking("Lecture B", 1, 4),
        Booking("Lecture C", 3, 5),
        Booking("Lecture D", 0, 6),
        Booking("Lecture E", 5, 7),
        Booking("Lecture F", 8, 9),
        Booking("Lecture G", 5, 9),
        Booking("Lecture H", 6, 10),
    ]


def clock_time(hour_offset):
    hour = 8 + hour_offset
    return f"{hour:02d}:00"


def print_results(bookings, selected):
    selected_names = {b.name for b in selected}
    print("All booking requests:")
    for booking in sorted(bookings, key=lambda b: (b.start, b.finish)):
        status = "ACCEPTED" if booking.name in selected_names else "DECLINED"
        print(f"{booking.name:10} {clock_time(booking.start)}-{clock_time(booking.finish)}  {status}")

    print(f"\nAccepted {len(selected)} of {len(bookings)} requests:")
    for booking in selected:
        print(f"- {booking.name}: {clock_time(booking.start)}-{clock_time(booking.finish)}")


def make_plot(bookings, selected, output="hall_schedule.png"):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is not installed; skipping the chart. Install it with: python -m pip install matplotlib")
        return

    accepted = {b.name for b in selected}
    ordered = sorted(bookings, key=lambda b: (b.start, b.finish))
    fig, ax = plt.subplots(figsize=(10, 5))

    for row, booking in enumerate(ordered):
        color = "#2e8b57" if booking.name in accepted else "#c9cdd3"
        ax.barh(row, booking.finish - booking.start, left=booking.start,
                height=0.62, color=color, edgecolor="white")
        ax.text(booking.start + (booking.finish - booking.start) / 2,
                row, booking.name, ha="center", va="center", fontsize=9,
                color="white" if booking.name in accepted else "#333333")

    ax.set_yticks(range(len(ordered)))
    ax.set_yticklabels([b.name for b in ordered])
    ax.invert_yaxis()
    ax.set_xticks(range(0, 11))
    ax.set_xticklabels([clock_time(t) for t in range(0, 11)], rotation=45)
    ax.set_xlim(0, 10)
    ax.set_xlabel("Time")
    ax.set_title("Smart Hall Booking — green = accepted, gray = declined")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    fig.savefig(output, dpi=180)
    plt.close(fig)
    print(f"\nChart saved as {output}")


def main():
    bookings = sample_bookings()
    selected = select_bookings(bookings)
    print_results(bookings, selected)
    make_plot(bookings, selected)


if __name__ == "__main__":
    main()
