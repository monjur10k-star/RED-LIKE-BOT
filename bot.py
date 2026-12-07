
import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing!")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🔥 Welcome to RED LIKE BOT!\n\n"
        "Send your Free Fire UID to check its format.\n"
        "Use /help for instructions."
    )

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(
        message,
        "📌 RED LIKE BOT Help\n"
        "Send your numeric Free Fire UID.\n"
        "This bot only checks UID format."
    )

@bot.message_handler(func=lambda message: True)
def check_uid(message):
    uid = message.text.strip()

    if uid.isdigit() and 5 <= len(uid) <= 15:
        bot.reply_to(message, "✅ UID format looks valid!")
    else:
        bot.reply_to(message, "❌ Please send a numeric UID.")

bot.infinity_polling()
