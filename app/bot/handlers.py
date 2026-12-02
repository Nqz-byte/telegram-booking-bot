
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.enums import ParseMode

from app.utils.validators import (
    validate_booking_reference
)

from app.services.booking_service import (
    check_booking
)

from app.utils.formatters import (
    format_booking_status
)


router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):

    welcome_message = (
        "Hello! Welcome to <b>Booking Assistant</b>.\n\n"
        "I can help you check your reservation status.\n\n"
        "Please send your Booking Reference "
        "to get your booking details.\n\n"
        "Example: <code>BK-2026-00125</code>"
    )

    await message.answer(
        welcome_message,
        parse_mode=ParseMode.HTML
    )


@router.message()
async def booking_handler(
    message: Message,
    db_pool
):

    if not message.text:
        await message.answer(
            "Please send your Booking Reference as text."
        )
        return

    reference = message.text.strip().upper()

    if not validate_booking_reference(reference):

        await message.answer(
            "Invalid Booking Reference format.\n\n"
            "Please use this format:\n"
            "<code>BK-2026-00125</code>",
            parse_mode=ParseMode.HTML
        )

        return

    user = message.from_user

    if user is None:
        return

    try:

        telegram_user_id = user.id

        from app.database.booking_repository import (
            save_telegram_user
        )

        database_user_id = await save_telegram_user(
            db_pool,
            user
        )

        result = await check_booking(
            db_pool,
            database_user_id,
            reference
        )

        if result is None:

            await message.answer(
                "Sorry, we couldn't find a booking "
                "with that reference.\n\n"
                "Please check your Booking Reference "
                "and try again."
            )

            return

        response = format_booking_status(result)

        await message.answer(
            response,
            parse_mode=ParseMode.HTML
        )

    except Exception:

        import logging

        logging.exception(
            "Error while processing booking lookup."
        )

        await message.answer(
            "We're temporarily unable to retrieve "
            "your booking details.\n\n"
            "Please try again shortly."
        )
