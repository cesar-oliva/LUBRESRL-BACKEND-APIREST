def parse_percentage(value: str) -> float:
    if not value or value == "-----":
        return 0.0

    try:
        return float(value)
    except ValueError:
        return 0.0