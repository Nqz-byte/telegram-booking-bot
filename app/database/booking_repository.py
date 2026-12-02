import aiomysql
async def save_telegram_user(pool, user):
    async with pool.acquire() as conn:
        async with conn.cursor() as cursor:

            await cursor.execute(
                """
                INSERT INTO telegram_users (
                    telegram_id,
                    username,
                    first_name
                )
                VALUES (%s, %s, %s) AS new_user
                ON DUPLICATE KEY UPDATE
                    username = new_user.username,
                    first_name = new_user.first_name
                """,
                (
                    user.id,
                    user.username,
                    user.first_name
                )
            )

            await cursor.execute(
                """
                SELECT id
                FROM telegram_users
                WHERE telegram_id = %s
                """,
                (user.id,)
            )

            result = await cursor.fetchone()

            return result[0]


async def get_booking_by_reference(pool, reference):
    async with pool.acquire() as conn:
        async with conn.cursor(
            aiomysql.DictCursor
        ) as cursor:

            await cursor.execute(
                """
                SELECT
                    id,
                    reference_code,
                    status,
                    booking_date,
                    booking_time,
                    location,
                    updated_at
                FROM bookings
                WHERE reference_code = %s
                LIMIT 1
                """,
                (reference,)
            )

            return await cursor.fetchone()


async def get_booking_history(pool, booking_id):
    async with pool.acquire() as conn:
        async with conn.cursor(
            aiomysql.DictCursor
        ) as cursor:

            await cursor.execute(
                """
                SELECT
                    old_status,
                    new_status,
                    description,
                    created_at
                FROM booking_updates
                WHERE booking_id = %s
                ORDER BY created_at ASC, id ASC
                """,
                (booking_id,)
            )

            return await cursor.fetchall()


async def save_lookup_log(
    pool,
    user_id,
    reference,
    result
):
    async with pool.acquire() as conn:
        async with conn.cursor() as cursor:

            await cursor.execute(
                """
                INSERT INTO booking_lookup_logs
                    (telegram_user_id, reference_code, result)
                VALUES (%s, %s, %s)
                """,
                (
                    user_id,
                    reference,
                    result
                )
            )

