from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command
from config import SHUFFLE_URL, ADMIN_IDS
from database import get_user, add_or_update_user
from utils.keyboard import main_menu
from utils.image import create_blurred_image
from utils.qr import generate_qr
from payments.nowpayments import create_payment
import asyncio

user_router = Router()

@user_router.message(Command("start"))
async def start(message: Message):
    await add_or_update_user(message.from_user.id, message.from_user.username)
    await message.answer(
        "<b>👋 Welcome to Obsidiancircle Sports Prediction Bot!</b>\n\n"
        "Accurate predictions • High win rate\n\n"
        "First, register via my Shuffle link:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await message.answer(
        "🔗 Click below to register",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[[
            InlineKeyboardButton(text="Register on Shuffle", url=SHUFFLE_URL)
        ]])
    )

@user_router.message(F.text == "🔓 Unlock Premium")
async def unlock_premium(message: Message):
    user = await get_user(message.from_user.id)
    if not user or user["status"] != "approved":
        return await message.answer("❌ You must be verified first!", reply_markup=main_menu())

    # Example premium (add real one in DB)
    await message.answer_photo(
        photo=await create_blurred_image("media/premium/example.jpg"),  # Put your image here
        caption="<b>💎 PREMIUM PREDICTION</b>\n\nPrice: $29\n\nTap button to unlock full image + VIP link.",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[[
            InlineKeyboardButton(text="💰 Pay $29 & Unlock", callback_data="pay_premium")
        ]])
    )

@user_router.callback_query(F.data == "pay_premium")
async def handle_payment(callback: CallbackQuery):
    payment = await create_payment()
    if payment.get("status") != "success":
        return await callback.answer("Payment error", show_alert=True)

    address = payment["pay_address"]
    amount = payment["pay_amount"]
    qr = generate_qr(address)

    await callback.message.answer_photo(
        photo=qr,
        caption=f"""<b>Pay {amount} USDT</b>\n\n<code>{address}</code>\n\nSend exactly this amount.\nAfter payment click "✅ I Paid".""",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="✅ I Paid", callback_data=f"confirm_{payment['payment_id']}")],
            [InlineKeyboardButton(text="❌ Cancel", callback_data="cancel")]
        ])
    )
