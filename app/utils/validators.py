
import re


def validate_booking_reference(reference):

    if not reference:
        return False

    pattern = r"^BK-\d{4}-\d{5}$"

    return bool(
        re.fullmatch(pattern, reference.strip())
    )