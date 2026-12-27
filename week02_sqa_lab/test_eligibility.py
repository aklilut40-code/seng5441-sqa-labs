import pytest
from eligibility import can_register


@pytest.mark.parametrize(
    "student_is_active,available_seats,expected",
    [
        (True, 3, True),    # PRJ-01: Active; seats available
        (False, 3, False),  # PRJ-02: Inactive; seats available
        (True, 1, True),    # PRJ-03: Active; exactly one seat
        (True, 0, False),   # PRJ-04: Active; no seats
    ],
)
def test_registration_decisions(student_is_active, available_seats, expected):
    assert can_register(student_is_active, available_seats) is expected


def test_prj05_negative_seats_raises_value_error():
    with pytest.raises(ValueError):
        can_register(True, -1)


def test_prj06_decimal_seats_raises_type_error():
    with pytest.raises(TypeError):
        can_register(True, 1.5)
