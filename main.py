import telebot

#conexion con nuestro bot
TOKEN = '8276108764:AAEAy_iwGYEZvzA23itefCraaXKDG7cMlaw'
bot = telebot.TeleBot(TOKEN)


#creacion de comandos simples como /start y /help

@bot.message_handler(commands=['start'])
def sen_welcome(message):
    bot.reply_to(message, 'Hola soy tu primer bot creado con telebot')

# Mueve el comando /help a la segunda función
@bot.message_handler(commands=['help'])
def sen_help(message):
    bot.reply_to(message, 'puedes interactuar conmigo usando comandos. solo respondo a /start y /help')


@bot.message_handler(func=lambda m:True)
def echo_all(message):
    bot.reply_to(message, message.text)


# Corrige la condición __name__ == "__main__"
if __name__ == "__main__":
    bot.polling(none_stop=True)