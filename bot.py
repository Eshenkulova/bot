import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, Poll, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

BOT_TOKEN = "8543648481:AAFzuRVWp2PjbzoMeY0dPiMdSMoRDFgflDY"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

quiz = [
    {
        "question": "Столица Кыргызстана?",
        "options": ["Ош", "Бишкек", "Талас", "Нарын"],
        "correct": 1,
    },
    {
        "question": "Какой язык используется для этого бота?",
        "options": ["Java", "Python", "C++", "PHP"],
        "correct": 1,
    },
    {
        "question": "Сколько планет в Солнечной системе?",
        "options": ["7", "8", "9", "10"],
        "correct": 1,
    },
    {
        "question": "Какое животное символ Кыргызстана?",
        "options": ["Барс", "Орел", "Волк", "Конь"],
        "correct": 0,
    },
    {
        "question": "HTML — это?",
        "options": ["Язык программирования", "Язык разметки", "ОС", "БД"],
        "correct": 1,
    },
    {
        "question": "Сколько байт в килобайте?",
        "options": ["1000", "1024", "512", "2048"],
        "correct": 1,
    },
    {
        "question": "Кто создал Python?",
        "options": ["Илон Маск", "Гвидо ван Россум", "Билл Гейтс", "Линус Торвальдс"],
        "correct": 1
    },
    {
        "question": "Какой океан самый большой?",
        "options": ["Атлантический", "Индийский", "Тихий", "Северный"],
        "correct": 2,
     },
    {
        "question": "Git — это?",
        "options": ["Редактор", "СУБД", "Система контроля версий", "Язык"],
        "correct": 2,
    },
    {
        "question": "2 + 2 × 2 = ?",
        "options": ["6", "8", "4", "10"],
        "correct": 0,
    }
]

@dp.message(Command("start"))
async def start(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="▶️ Начать викторину", callback_data="start_quiz")],
        [InlineKeyboardButton(text="📤 Поделиться викториной", switch_inline_query="")]
    ])

    await message.answer(
        "Привет! 👋\nЭто викторина из 10 вопросов с картинками 🖼️\nНажми кнопку ниже 👇",
        reply_markup=kb
    )

@dp.callback_query(F.data == "start_quiz")
async def start_quiz(callback):
    for q in quiz:
        await bot.send_poll(
            chat_id=callback.message.chat.id,
            question=q["question"],
            options=q["options"],
            correct_option_id=q["correct"],
            type="quiz",
            is_anonymous=False
        )
        await asyncio.sleep(1)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
