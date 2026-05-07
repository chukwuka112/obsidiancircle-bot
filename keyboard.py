from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🎁 Free Predictions")],
            [KeyboardButton(text="🔓 Unlock Premium")],
            [KeyboardButton(text="💰 Tip Me")],
            [KeyboardButton(text="👤 My Profile"), KeyboardButton(text="ℹ️ Help")]
        ],
        resize_keyboard=True,
        persistent=True
    )

def admin_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            ["📊 Stats", "📢 Broadcast"],
            ["📸 Upload Free", "💎 Upload Premium"],
            ["👥 Users", "🏠 Main Menu"]
        ],
        resize_keyboard=True
    )
