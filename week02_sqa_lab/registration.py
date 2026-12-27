def can_register(student_is_active, available_seats):
    if not student_is_active:
        return False
    if available_seats <= 0:
        return False
    return True
