import telebot
import os
import threading
from flask import Flask

# Өз токеніңізді осында қойыңыз
TOKEN = "9172315075:AAGbwBopBcu9UZWIsQJ1nA5c4YrBHLDto5W"
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Сәлем! Мен Қанаттың ботымын! 🤖 Қалай көмектесе аламын?")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Сіз жаздыңыз: {message.text}")

@app.route('/')
def index():
    return "Бот үздіксіз жұмыс істеп тұр!"

def run_bot():
    bot.polling(none_stop=True)

if __name__ == "__main__":
    # Ботты бөлек ағында (thread) іске қосу
    threading.Thread(target=run_bot).start()
    # Веб-серверді іске қосу (Render үшін керек)
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
