import config
import datetime
import json
import re
import requests
import telebot

# Создаем экземпляр бота
bot = telebot.TeleBot(config.TELEGRAM_BOT_TOKEN)

# Запрашиваем страниу со случайной шуткой
answer = requests.get("https://randstuff.ru/joke/")

# Парсим
find = re.findall(r"<div id=\"joke\"><table class=\"text\"><tr><td>(.*)</td>",answer.text)
if len(find)>0:
    # Эмоджи
    emoji_clown = u'\U0001F921'
    emoji_alarm_clock = u'\U000023F0'
    emoji_smoking = u'\U0001F6AC'
    
    # Собираем сообщение
    message = emoji_clown + ' ' + find[0] + '\n' + emoji_alarm_clock + ' Перекур ' + emoji_smoking
    
    # Отправляем в чат
    bot.send_message(
        chat_id = config.TELEGRAM_CHAT_ID,
        text = message
    )