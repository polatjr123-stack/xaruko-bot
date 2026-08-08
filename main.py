import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

# Токен вашего бота
BOT_TOKEN = "8988469451:AAFyMKkEsqwX9gshcdHJ5XYFR0-weJnx8WM"

# Ваш личный логин администратора
ADMIN_USERNAME = "@xaruko_store"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def get_main_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💰 Прайс-лист UC (ПО ID)", callback_data="price_id"
                )
            ],
            [
                InlineKeyboardButton(
                    text="💳 Реквизиты для оплаты", callback_data="payment_info"
                )
            ],
            [
                InlineKeyboardButton(
                    text="👨‍💻 Связаться с админом",
                    url=f"https://t.me/{ADMIN_USERNAME.replace('@', '')}",
                )
            ],
        ]
    )
    return keyboard


@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    welcome_text = (
        f"<b>ASSALOMU ALEYKUM! 👋</b>\n\n"
        f"Добро пожаловать в сервис пополнений PUBG Mobile UC!\n"
        f"Быстрое и надежное пополнение 24/7.⚡️\n\n"
        f"Выберите нужное действие в меню ниже:"
    )
    await message.answer(
        welcome_text, parse_mode="HTML", reply_markup=get_main_keyboard()
    )


@dp.callback_query(F.data == "price_id")
async def show_price(callback: types.CallbackQuery):
    price_text = (
        "<b>💎 ПРАЙС-ЛИСТ UC (ПО ID)</b>\n\n"
        "🎫 30 + 2 UC — 7.000 сум\n"
        "🎫 60 + 3 UC — 13.000 сум\n"
        "🎫 300 + 37 UC — 60.000 сум\n"
        "🎫 600 + 84 UC — 120.000 сум\n"
        "🎫 1500 + 360 UC — 292.000 сум\n\n"
        "📌 <i>Для заказа переведите нужную сумму по реквизитам и отправьте чек и ваш PUBG ID админу!</i>"
    )
    await callback.message.edit_text(
        price_text, parse_mode="HTML", reply_markup=get_main_keyboard()
    )


@dp.callback_query(F.data == "payment_info")
async def show_payment(callback: types.CallbackQuery):
    payment_text = (
        "<b>💳 РЕКВИЗИТЫ ДЛЯ ОПЛАТЫ</b>\n\n"
        "<b>Оплата только на карту HUMO:</b>\n"
        "💳 <code>9860 1201 6323 8948</code>\n"
        "👤 Владелец: <b>Nafisa Mamatova</b>\n\n"
        "📌 <b>После оплаты отправьте скриншот чека и ваш PUBG ID админу!</b>"
    )
    await callback.message.edit_text(
        payment_text, parse_mode="HTML", reply_markup=get_main_keyboard()
    )


async def main():
    print("Бот успешно запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())