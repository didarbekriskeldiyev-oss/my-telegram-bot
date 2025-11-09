import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters

TOKEN = os.getenv("8008892130:AAE7Kip8lG2ndU4daM9cuXnSBbwyM-9DGoM")
OPENROUTER_API_KEY = os.getenv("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")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Сәлем 👩‍🏫 Мен Информатика апаймын. Сұрағыңды жаза бер 😊")

def ask_openrouter(question):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "deepseek/deepseek-chat",  # тегін модель, сапасы жақсы
        "messages": [
            {"role": "system", "content": "Сен оқушыларға түсіндіретін сыпайы информатика мұғалімісің. Жауапты қысқа, анық және мысалмен айт."},
            {"role": "user", "content": question}
        ]
    }

    try:
        res = requests.post(url, headers=headers, json=data, timeout=20)
        return res.json()["choices"][0]["message"]["content"]
    except:
        return "Бұл сұраққа әзір жауап бере алмай отырмын 😔"

async def reply_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    question = update.message.text
    answer = ask_openrouter(question)
    await update.message.reply_text(answer)

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_message))
    print("Информатика Апай іске қосылды ✅")
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
