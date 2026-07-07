
from telebot import types
import main_keybords


def show_azkar_menu(bot, callback):
    # Удаляем старое сообщение
    bot.delete_message(callback.message.chat.id, callback.message.message_id)
    # Отправляем новое
    bot.send_message(
        callback.message.chat.id,
        'Выберите нужную вам категорию:',
        reply_markup=main_keybords.azkar_menu_markup
    )
    return