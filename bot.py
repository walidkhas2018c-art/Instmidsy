from telegram.ext import Updater, MessageHandler, Filters
import openai, os

# ضيف مفتاح OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

def handle_message(update, context):
    user_text = update.message.text

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",  # فيك تستخدم gpt-4 إذا متوفر
        messages=[{"role": "user", "content": user_text}]
    )

    answer = response["choices"][0]["message"]["content"]
    update.message.reply_text(answer)

def main():
    TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    updater = Updater(TELEGRAM_TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()