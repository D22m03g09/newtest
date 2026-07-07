# bot.py
import telebot
from telebot import types
import azkars.azkar_category as azkar_category
import callback_query

TOKEN = '8608419286:AAF3pr6X9DNSQ3nhP7Vo9ASrm7LemoU3xKM'


bot = telebot.TeleBot(TOKEN)

main_markup = types.InlineKeyboardMarkup()
azkar_categori = types.InlineKeyboardButton('Азкары', callback_data='Азкары')
dua_category = types.InlineKeyboardButton('Другие дуа', callback_data='Дуа')

main_markup.add(azkar_categori)
main_markup.add(dua_category)

def main_menu(callback):
    bot.edit_message_text(
        'Главное меню', 
        chat_id = callback.message.chat.id, 
        message_id = callback.message.message_id, 
        reply_markup = main_markup
    )

@bot.message_handler(commands=['start'])
def main_menu(message):
    bot.send_message(message.chat.id,'''
Ас-саляму 'алейкум Ва-рохьмату-Ллаhи Ва-барокатуh.
                     
Это бот для чтения азкаров, дуа и так далее. 
Напоминаю что на данный момент бот находится в разроботке, возможны баги.
'''
, reply_markup=main_markup)

@bot.callback_query_handler(func=lambda callback: True)
def callback_message(callback):
    if callback.data == 'Азкары':
        azkar_category.show_azkar_menu(bot, callback)
    elif callback.data == 'Дуа':
        bot.send_message(callback.message.chat.id, 'Пока-что недоступно')

    else: 
        callback_query.priem(callback.data, bot, callback)


 

bot.polling(none_stop=True)

