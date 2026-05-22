import os
import telebot
from instagrapi import Client

# هاد السطر كيجيب التوكن من الإعدادات ديال Render (Environment Variables)
# يعني التوكن كيبقى مخبي، وما كيشوفو حد في GitHub
TOKEN = os.environ.get('TOKEN')
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "مرحباً! أنا بوت إنستغرام الخاص بك. أرسل لي الـ SessionID للبدء.")

@bot.message_handler(func=lambda m: True)
def handle_message(message):
    session_id = message.text
    cl = Client()
    
    try:
        cl.login_by_sessionid(session_id)
        bot.send_message(message.chat.id, "✅ تم الربط بنجاح!")
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ خطأ: تأكد من صحة الـ SessionID.\n{e}")

if __name__ == "__main__":
    bot.infinity_polling()
