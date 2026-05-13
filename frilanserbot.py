import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

# ===== TOKEN =====
TOKEN = "8611065050:AAGlUXl_XLAi52trMrpK9Mkwy_sw5Z7N4_g"

# ===== ADMIN ID =====
ADMIN_ID = 7743547979

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ===== MENU =====
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📌 Xizmatlar")],
        [
            KeyboardButton(text="🖼 Portfolio"),
            KeyboardButton(text="💰 Narxlar")
        ],
        [
            KeyboardButton(text="📞 Bog‘lanish"),
            KeyboardButton(text="📝 Buyurtma berish")
        ],
        [
            KeyboardButton(text="ℹ️ Men haqimda"),
            KeyboardButton(text="💳 To‘lov")
        ]
    ],
    resize_keyboard=True
)

# ===== START =====
@dp.message(CommandStart())
async def start(message: Message):

    text = (
        "Assalomu alaykum 👋\n\n"
        "Men Isomiddinov Asadulla ning shaxsiy freelancer botiman.\n\n"
        "Kerakli bo‘limni tanlang ⬇️"
    )

    await message.answer(text, reply_markup=menu)

# ===== XIZMATLAR =====
@dp.message(F.text == "📌 Xizmatlar")
async def services(message: Message):

    text = (
        "📌 Xizmatlar:\n\n"
        "🎓 Kurs ishlari\n"
        "📊 Taqdimotlar\n"
        "📝 Referatlar\n"
        "📚 Mustaqil ishlar\n"
        "💻 Python dasturlash\n"
        "🤖 Telegram botlar"
    )

    await message.answer(text)

# ===== PORTFOLIO =====
@dp.message(F.text == "🖼 Portfolio")
async def portfolio(message: Message):

    text = (
        "🖼 Portfolio:\n\n"
        "✔️ Telegram botlar\n"
        "✔️ Python loyihalar\n"
        "✔️ Talaba ishlari"
    )

    await message.answer(text)

# ===== NARXLAR =====
@dp.message(F.text == "💰 Narxlar")
async def prices(message: Message):

    text = (
        "💰 Narxlar:\n\n"
        "🎓 Kurs ishi — 50 000 so‘m\n"
        "📊 Taqdimot — 25 000 so‘m\n"
        "📝 Referat — 30 000 so‘m\n"
        "📚 Mustaqil ish — 30 000 so‘m"
    )

    await message.answer(text)

# ===== BOG‘LANISH =====
@dp.message(F.text == "📞 Bog‘lanish")
async def contact(message: Message):

    text = (
        "📞 Bog‘lanish:\n\n"
        "👤 Ism: Isomiddinov Asadulla\n"
        "📱 Telefon: 95 940 03 02\n"
        "📸 Instagram: asadulla_saydullayev1ch\n"
        "💬 Telegram: @isomiddinov_0302"
    )

    await message.answer(text)

# ===== MEN HAQIMDA =====
@dp.message(F.text == "ℹ️ Men haqimda")
async def about(message: Message):

    text = (
        "ℹ️ Men haqimda:\n\n"
        "👤 Isomiddinov Asadulla\n"
        "💻 Python dasturchi va freelancer\n\n"
        "📢 Kanal: https://t.me/ilmiy_ishlar5"
    )

    await message.answer(text)

# ===== TO‘LOV =====
@dp.message(F.text == "💳 To‘lov")
async def payment(message: Message):

    text = (
        "💳 To‘lov:\n\n"
        "🏦 Karta raqam:\n"
        "4198 1300 8647 8087\n\n"
        "📌 To‘lovdan so‘ng ish boshlanadi."
    )

    await message.answer(text)

# ===== BUYURTMA (1 CLICK) =====
@dp.message(F.text == "📝 Buyurtma berish")
async def order(message: Message):

    user = message.from_user

    # ADMINGA YUBORISH
    await bot.send_message(
        ADMIN_ID,
        f"📥 YANGI BUYURTMA\n\n"
        f"👤 Ism: {user.full_name}\n"
        f"🆔 ID: {user.id}\n"
        f"📩 Username: @{user.username}\n\n"
        f"📌 User buyurtma tugmasini bosdi"
    )

    # USERGA JAVOB
    await message.answer(
        "✅ Buyurtmangiz qabul qilindi!\n"
        "📞 Admin tez orada siz bilan bog‘lanadi."
    )

# ===== UNKNOWN =====
@dp.message()
async def unknown(message: Message):
    await message.answer("Kerakli bo‘limni menyudan tanlang ⬇️")

# ===== RUN =====
async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())