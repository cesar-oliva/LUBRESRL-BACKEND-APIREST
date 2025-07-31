from datetime import timedelta


def calculate_trip_days(trip):
    if not trip.start_date or not trip.end_date:
        return 0, 0, 0

    trip_length = (trip.end_date - trip.start_date).days + 1
    full_weeks = trip_length // 7
    remaining_days = trip_length % 7

    used_days = full_weeks * 7
    weekdays = 0
    saturdays = 0

    for i in range(remaining_days):
        current_day = trip.start_date + timedelta(days=i)
        weekday = current_day.weekday()

        if weekday < 5:  # Monday to Friday
            used_days += 1
            weekdays += 1
        elif weekday == 5:  # Saturday
            used_days += 0.5
            saturdays += 0.5

    return used_days, weekdays, saturdays


def calculate_adjustment(weekdays, saturdays):
    laborable_sum = weekdays + saturdays
    adjustment = 0

    if 0 < laborable_sum <= 5.5:
        adjustment = 1.5
    elif laborable_sum > 5.5:
        full_blocks = int(laborable_sum // 5.5)
        remainder = laborable_sum % 5.5
        adjustment += full_blocks * 1.5
        if remainder > 0:
            adjustment += 1.5

    return adjustment
