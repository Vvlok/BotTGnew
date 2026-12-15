import telebot
import config

bot = telebot.TeleBot(config.token)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я эхо-бот. Напиши мне текст или отправь фото.")

@bot.message_handler(commands=['info'])
def send_info(message):
    bot.reply_to(message, "Я учебный бот, написанный на Python с использованием библиотеки pyTelegramBotAPI.")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    bot.reply_to(message, "Отличное фото!")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()
