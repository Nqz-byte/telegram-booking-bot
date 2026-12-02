from datetime import time, timedelta
import html
from html import escape


def format_booking_status(data):

    booking = data["booking"]
    history = data["history"]

    status = escape(str(booking["status"]).upper())
    reference = escape(str(booking["reference_code"]))
    location = escape(str(booking["location"]))

    booking_date = booking["booking_date"].strftime(
        "%d %B %Y"
    )

    booking_time = format_time(booking["booking_time"])

    updated_at = booking["updated_at"]

    if updated_at:
        updated_text = updated_at.strftime(
            "%d %B %Y, %H:%M"
        )
    else:
        updated_text = "Not available"

    message = (
        "📋 <b>BOOKING DETAILS</b>\n\n"
        f"Reference: <code>{reference}</code>\n"
        f"Status: <b>{status}</b>\n"
        f"Date: {booking_date}\n"
        f"Time: {booking_time}\n"
        f"Location: {location}\n"
        f"Last Updated: {updated_text}\n"
    )

    message += "\n<b>BOOKING HISTORY</b>\n"

    if history:

        for item in history:

            old_status = item["old_status"] or "Initial"

            new_status = item["new_status"]

            description = (
                item["description"] or "-"
            )

            created_at = item["created_at"].strftime(
                "%d %B %Y, %H:%M"
            )

            message += (
                f"\n• {escape(old_status)} "
                f"→ <b>{escape(new_status)}</b>\n"
                f"  {escape(description)}\n"
                f"  <i>{created_at}</i>\n"
            )

    else:

        message += "\nNo booking history available.\n"

    return message

def format_time(value):
    if value is None:
        return "-"

    if isinstance(value, time):
        return value.strftime("%H:%M")

    if isinstance(value, timedelta):
        total_seconds = int(value.total_seconds())

        hours = (total_seconds // 3600) % 24
        minutes = (total_seconds % 3600) // 60

        return f"{hours:02d}:{minutes:02d}"

    return str(value)