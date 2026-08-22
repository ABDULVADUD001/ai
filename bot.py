import os
import asyncio

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

client = OpenAI(api_key=OPENAI_API_KEY)


@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(
        "🤖 Salom!\n\n"
        "Men AI yordamchiman.\n"
        "Savolingizni yozing — javob beraman."
    )


@dp.message()
async def ai_answer(message: types.Message):
    try:
        response = client.responses.create(
            model="gpt-5.6",
            input=message.text
        )

        await message.answer(response.output_text)

    except Exception as e:
        print("ERROR:", e)
        await message.answer("❌ Xatolik yuz berdi.")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
