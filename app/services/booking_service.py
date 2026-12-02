
from app.database.booking_repository import (
    get_booking_by_reference,
    get_booking_history,
    save_lookup_log
)


async def check_booking(pool, user_id, reference):

    booking = await get_booking_by_reference(
        pool,
        reference
    )

    if booking is None:

        await save_lookup_log(
            pool,
            user_id,
            reference,
            "not_found"
        )

        return None

    history = await get_booking_history(
        pool,
        booking["id"]
    )

    await save_lookup_log(
        pool,
        user_id,
        reference,
        "found"
    )

    return {
        "booking": booking,
        "history": history
    }