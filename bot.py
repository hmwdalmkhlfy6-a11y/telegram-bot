import telebot

TOKEN = "8745583664:AAG0nkHH2K8x7ydfMdV1IeFXF7TRji5_kUo"

bot = telebot.TeleBot(TOKEN)

@@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "البوت يعمل بنجاح")

bot.infinity_polling()
