import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    InlineQuery,
    InlineQueryResultArticle,
    InputTextMessageContent,
    WebAppInfo,
)

# ==============================================================================
# НАЛАШТУВАННЯ (заповніть своїми даними або задайте через змінні середовища)
# ==============================================================================
BOT_TOKEN = os.getenv("BOT_TOKEN", "ВСТАВТЕ_ТОКЕН_ВІД_BOTFATHER")
# HTTPS-посилання на вашу сторінку (GitHub Pages / Vercel / Netlify)
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://cujoulo.github.io/telegram-rose/")
# Пряме посилання на Mini App після команди /newapp у @BotFather
# Формат: https://t.me/<username_бота>/<short_name_аппки>
DIRECT_MINIAPP_URL = os.getenv("DIRECT_MINIAPP_URL", "https://t.me/ваш_бот/rose")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: types.Message) -> None:
    """Кнопка прямо всередині діалогу з ботом для швидкого тесту."""
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="відкрити 🌸",
                    web_app=WebAppInfo(url=WEBAPP_URL),
                )
            ]
        ]
    )
    await message.answer("для тебе 🌸", reply_markup=kb)


@dp.inline_query()
async def handle_inline(query: InlineQuery) -> None:
    """
    Викликається в будь-якому особистому чаті, коли ви набираєте:
      @ваш_бот
    або:
      @ваш_бот Оля   (тоді заголовок у Mini App стане «для Оля:»)
    """
    custom_text = query.query.strip()
    message_text = custom_text if custom_text else "для тебе 🌸"

    # Якщо ввели коротке ім'я (латиницею/цифрами/підкресленням), можна передати як startapp
    app_url = DIRECT_MINIAPP_URL
    if custom_text and len(custom_text) <= 24 and all(c.isalnum() or c in "_-" for c in custom_text):
        app_url = f"{DIRECT_MINIAPP_URL}?startapp={custom_text}"

    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="відкрити",
                    url=app_url,
                )
            ]
        ]
    )

    results = [
        InlineQueryResultArticle(
            id="rose-bloom-1",
            title="Надіслати 3D-троянду 🌸",
            description=f'Повідомлення: "{message_text}" + кнопка «відкрити»',
            input_message_content=InputTextMessageContent(message_text=message_text),
            reply_markup=kb,
        )
    ]

    await query.answer(results, cache_time=1, is_personal=True)


async def main() -> None:
    print("Бот запущений! Наберіть @ваш_бот у будь-якому чаті Telegram.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
