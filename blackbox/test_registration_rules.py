import pytest
from registration_rules import can_register

@pytest.mark.parametrize(
    "active, no_conflict, seats, expected",
    [
        (True,  True,  True,  "Approved"),  # DT-01
        (False, True,  True,  "Rejected"),  # DT-02
        (True,  False, True,  "Rejected"),  # DT-03
        (True,  True,  False, "Rejected"),  # DT-04
        (False, False, False, "Rejected"),  # DT-05
    ],
)
def test_registration(active, no_conflict, seats, expected):
    assert can_register(active, no_conflict, seats) == expected
    