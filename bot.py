import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, WebAppInfo

TOKEN = "8311695858:AAGWDSTRGxoIaHBqGd6d9iHzwuBfYG7kq_Q"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn = KeyboardButton("Menu", web_app=WebAppInfo(url="https://tojimahal.netlify.app/"))
    markup.add(btn)
    bot.send_message(message.chat.id, "Assalomu aleykum Toji Mahal cafesiga xush kelibsiz menudan foydalanishingiz mumkin", reply_markup=markup)

bot.polling()