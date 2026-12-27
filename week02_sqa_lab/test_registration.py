from registration import can_register


def test_active_student_with_available_seat_can_register():
    assert can_register(True, 5) is True


def test_inactive_student_cannot_register():
    assert can_register(False, 5) is False


def test_no_available_seats_prevents_registration():
    assert can_register(True, 0) is False
