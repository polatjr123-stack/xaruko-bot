import asyncio
import uuid

from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage


# =========================
# НАСТРОЙКИ
# =========================

BOT_TOKEN = "8988469451:AAElDw6IRMx-sGnOt_Uci2ixbSKHojAbEMM"

ADMIN_USERNAME = "xaruko_store"

PAYMENT_CARD = "9860 1201 6323 8948"
PAYMENT_OWNER = "Nafisa Mamatova"


# =========================
# ЗАПУСК БОТА
# =========================

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())


# =========================
# СОСТОЯНИЯ
# =========================

class OrderState(StatesGroup):
    waiting_for_id = State()
    waiting_for_confirm = State()


# =========================
# UC ПАКЕТЫ
# =========================

PACKAGES = {
    "30": ("30 + 2 UC", 7000),
    "60": ("60 + 3 UC", 13000),
    "300": ("300 + 37 UC", 60000),
    "600": ("600 + 84 UC", 120000),
    "1500": ("1500 + 360 UC", 292000),
}


# =========================
# ГЛАВНОЕ МЕНЮ
# =========================

def main_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💎 Купить UC",
                    callback_data="buy"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📋 Прайс-лист",
                    callback_data="price"
                ),
                InlineKeyboardButton(
                    text="💳 Оплата",
                    callback_data="payment"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📦 Мои заказы",
                    callback_data="orders"
                )
            ],
            [
                InlineKeyboardButton(
                    text="👨‍💻 Поддержка",
                    url="https://t.me/xaruko_store"
                )
            ]
        ]
    )


def back_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⬅️ Главное меню",
                    callback_data="main"
                )
            ]
        ]
    )


# =========================
# /START
# =========================

@dp.message(CommandStart())
async def start(
    message: types.Message,
    state: FSMContext
):

    await state.clear()

    text = (
        "<b>ASSALOMU ALEYKUM! 👋</b>\n\n"
        "Добро пожаловать в <b>Xaruko UC</b> 💎\n\n"
        "🎮 Пополнение PUBG Mobile UC\n"
        "⚡ Быстро и удобно\n"
        "🕐 Работаем 24/7\n\n"
        "<b>Выберите нужное действие:</b>"
    )

    await message.answer(
        text,
        parse_mode="HTML",
        reply_markup=main_keyboard()
    )


# =========================
# ГЛАВНОЕ МЕНЮ
# =========================

@dp.callback_query(F.data == "main")
async def main_menu(
    callback: types.CallbackQuery,
    state: FSMContext
):

    await state.clear()

    await callback.message.edit_text(
        "<b>💎 Xaruko UC</b>\n\n"
        "Выберите нужное действие 👇",
        parse_mode="HTML",
        reply_markup=main_keyboard()
    )

    await callback.answer()


# =========================
# ПРАЙС
# =========================

@dp.callback_query(F.data == "price")
async def show_price(callback: types.CallbackQuery):

    text = (
        "<b>💎 ПРАЙС-ЛИСТ UC</b>\n\n"
        "🎫 30 + 2 UC — <b>7.000 сум</b>\n"
        "🎫 60 + 3 UC — <b>13.000 сум</b>\n"
        "🎫 300 + 37 UC — <b>60.000 сум</b>\n"
        "🎫 600 + 84 UC — <b>120.000 сум</b>\n"
        "🎫 1500 + 360 UC — <b>292.000 сум</b>\n\n"
        "💎 Нажмите «Купить UC», чтобы оформить заказ."
    )

    await callback.message.edit_text(
        text,
        parse_mode="HTML",
        reply_markup=back_keyboard()
    )

    await callback.answer()


# =========================
# ОПЛАТА
# =========================

@dp.callback_query(F.data == "payment")
async def show_payment(callback: types.CallbackQuery):

    text = (
        "<b>💳 РЕКВИЗИТЫ ДЛЯ ОПЛАТЫ</b>\n\n"
        "<b>Оплата на карту HUMO:</b>\n\n"
        f"💳 <code>{PAYMENT_CARD}</code>\n"
        f"👤 Владелец: <b>{PAYMENT_OWNER}</b>\n\n"
        "📌 После оплаты сохраните чек."
    )

    await callback.message.edit_text(
        text,
        parse_mode="HTML",
        reply_markup=back_keyboard()
    )

    await callback.answer()


# =========================
# КУПИТЬ UC
# =========================

@dp.callback_query(F.data == "buy")
async def buy(callback: types.CallbackQuery):

    buttons = []

    for key, (name, price) in PACKAGES.items():

        price_text = f"{price:,}".replace(",", ".")

        buttons.append([
            InlineKeyboardButton(
                text=f"💎 {name} — {price_text} сум",
                callback_data=f"package_{key}"
            )
        ])

    buttons.append([
        InlineKeyboardButton(
            text="⬅️ Главное меню",
            callback_data="main"
        )
    ])

    await callback.message.edit_text(
        "<b>💎 ПОКУПКА UC</b>\n\n"
        "Выберите нужный пакет:",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=buttons
        )
    )

    await callback.answer()


# =========================
# ВЫБОР ПАКЕТА
# =========================

@dp.callback_query(F.data.startswith("package_"))
async def select_package(
    callback: types.CallbackQuery,
    state: FSMContext
):

    key = callback.data.replace("package_", "")

    if key not in PACKAGES:

        await callback.answer(
            "❌ Пакет не найден",
            show_alert=True
        )

        return

    name, price = PACKAGES[key]

    await state.update_data(
        package_name=name,
        price=price
    )

    await callback.message.edit_text(
        "<b>🎮 ШАГ 1</b>\n\n"
        "Отправьте ваш <b>PUBG ID</b>.\n\n"
        "Например:\n"
        "<code>51234567890</code>\n\n"
        "📌 ID должен состоять только из цифр.",
        parse_mode="HTML"
    )

    await state.set_state(
        OrderState.waiting_for_id
    )

    await callback.answer()


# =========================
# ПОЛУЧЕНИЕ PUBG ID
# =========================

@dp.message(OrderState.waiting_for_id)
async def receive_id(
    message: types.Message,
    state: FSMContext
):

    if not message.text:

        await message.answer(
            "❌ Отправьте PUBG ID цифрами."
        )

        return

    pubg_id = message.text.strip()

    if not pubg_id.isdigit():

        await message.answer(
            "❌ PUBG ID должен содержать только цифры.\n\n"
            "Попробуйте ещё раз:"
        )

        return

    data = await state.get_data()

    await state.update_data(
        pubg_id=pubg_id
    )

    price = f"{data['price']:,}".replace(",", ".")

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Подтвердить",
                    callback_data="confirm"
                )
            ],
            [
                InlineKeyboardButton(
                    text="❌ Отменить",
                    callback_data="cancel"
                )
            ]
        ]
    )

    text = (
        "<b>🔎 ПРОВЕРЬТЕ ЗАКАЗ</b>\n\n"
        f"💎 Пакет: <b>{data['package_name']}</b>\n"
        f"💰 Цена: <b>{price} сум</b>\n"
        f"🎮 PUBG ID: <code>{pubg_id}</code>\n\n"
        "Всё правильно?"
    )

    await message.answer(
        text,
        parse_mode="HTML",
        reply_markup=keyboard
    )

    await state.set_state(
        OrderState.waiting_for_confirm
    )


# =========================
# ПОДТВЕРЖДЕНИЕ ЗАКАЗА
# =========================

@dp.callback_query(F.data == "confirm")
async def confirm_order(
    callback: types.CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    if not data:

        await callback.answer(
            "❌ Заказ больше недоступен.",
            show_alert=True
        )

        return

    order_id = str(uuid.uuid4())[:8].upper()

    price = f"{data['price']:,}".replace(",", ".")

    text = (
        "<b>✅ ЗАКАЗ СОЗДАН!</b>\n\n"
        f"🆔 Заказ: <code>#{order_id}</code>\n"
        f"💎 UC: <b>{data['package_name']}</b>\n"
        f"🎮 PUBG ID: <code>{data['pubg_id']}</code>\n"
        f"💰 Сумма: <b>{price} сум</b>\n\n"
        "<b>💳 ОПЛАТА</b>\n\n"
        f"💳 <code>{PAYMENT_CARD}</code>\n"
        f"👤 Получатель: <b>{PAYMENT_OWNER}</b>\n\n"
        "📸 После оплаты отправьте чек администратору:\n"
        "👉 @xaruko_store\n\n"
        "⏳ После проверки оплаты заказ будет обработан."
    )

    await callback.message.edit_text(
        text,
        parse_mode="HTML",
        reply_markup=back_keyboard()
    )

    await state.clear()

    await callback.answer(
        "Заказ создан! ✅"
    )


# =========================
# ОТМЕНА
# =========================

@dp.callback_query(F.data == "cancel")
async def cancel_order(
    callback: types.CallbackQuery,
    state: FSMContext
):

    await state.clear()

    await callback.message.edit_text(
        "<b>❌ Заказ отменён.</b>\n\n"
        "Вы можете оформить новый заказ.",
        parse_mode="HTML",
        reply_markup=main_keyboard()
    )

    await callback.answer()


# =========================
# МОИ ЗАКАЗЫ
# =========================

@dp.callback_query(F.data == "orders")
async def orders(callback: types.CallbackQuery):

    await callback.message.edit_text(
        "<b>📦 МОИ ЗАКАЗЫ</b>\n\n"
        "История заказов пока находится в разработке.",
        parse_mode="HTML",
        reply_markup=back_keyboard()
    )

    await callback.answer()


# =========================
# ЗАПУСК
# =========================

async def main():

    print("Xaruko UC запущен! 🚀")

    await bot.delete_webhook(
        drop_pending_updates=True
    )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())