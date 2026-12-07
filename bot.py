
import os
import threading
import telebot
from flask import Flask

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing!")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route("/")
def home():
    return "RED LIKE BOT is running!", 200

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "🔥 Welcome to RED LIKE BOT!\nSend your Free Fire UID to check its format.")

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(message, "📌 This bot only checks UID format.")

@bot.message_handler(func=lambda message: True)
def check_uid(message):
    uid = (message.text or "").strip()
    if uid.isdigit() and 5 <= len(uid) <= 15:
        bot.reply_to(message, "✅ UID format looks valid!")
    else:
        bot.reply_to(message, "❌ Please send a numeric UID.")

def run_bot():
    bot.infinity_polling()

threading.Thread(target=run_bot, daemon=True).start()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)
