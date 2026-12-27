def can_register(student_active, no_timetable_conflict, seats_available):
    if not student_active:
        return "Rejected"
    if not no_timetable_conflict:
        return "Rejected"
    if not seats_available:
        return "Rejected"
    return "Approved"
