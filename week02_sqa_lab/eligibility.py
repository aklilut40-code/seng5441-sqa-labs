def _validate_seats(available_seats):
    if isinstance(available_seats, bool) or not isinstance(available_seats, int):
        raise TypeError("available_seats must be a non-negative integer")
    if available_seats < 0:
        raise ValueError("available_seats cannot be negative")


def can_register(student_is_active, available_seats):
    # TODO 1: reject invalid seat data
    _validate_seats(available_seats)

    # TODO 2: reject inactive students
    if not student_is_active:
        return False

    # TODO 3: reject when no seats remain
    if available_seats == 0:
        return False

    # TODO 4: otherwise allow registration
    return True

