import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv
from database.user_service import get_or_create_user
from aiogram import F

from database.user_service import (
    get_user_by_telegram_id
)

from database.transaction_service import (
    create_transaction
)


load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: Message):

    user = get_or_create_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username,
        first_name=message.from_user.first_name
    )

    await message.answer(
        f"Привет, {user.first_name}! 👋"
    )

@dp.message(F.text)
async def expense_handler(message: Message):

    parts = message.text.split()

    if len(parts) < 2:
        return

    try:
        amount = float(parts[-1])
    except ValueError:
        return

    description = " ".join(parts[:-1])

    user = get_user_by_telegram_id(
        message.from_user.id
    )

    if not user:
        await message.answer(
            "Сначала выполните /start"
        )
        return

    create_transaction(
        user_id=user.id,
        amount=amount,
        description=description
    )

    await message.answer(
        f"✅ Расход добавлен\n\n"
        f"Сумма: {amount:.2f} €\n"
        f"Описание: {description}"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())