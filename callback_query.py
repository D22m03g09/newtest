from telebot import types
import azkars.morning.morning_azkars as morning_azkars
import azkars.evening.evening_azkars as evening_azkars
import azkars.after_prayer.after_prayer_azkars as after_prayer_azkars
import main_keybords


def priem(callback_data, bot, callback):
    if callback_data == 'Утренние':
        morning_azkars.morning_azkar_list(bot, callback)
    elif callback_data == 'Вечерние':
        evening_azkars.evening_azkar_list(bot, callback)
    elif callback_data == 'посленамаза':
        after_prayer_azkars.after_prayer_azkar_list(bot, callback)
    elif callback_data == 'Главное меню':
        bot.delete_message(callback.message.chat.id, callback.message.message_id)
        bot.send_message(
            callback.message.chat.id,
            'Главное меню',
            reply_markup=main_keybords.main_markup
        )
    
    elif callback_data.startswith('утренний_'):
        num = callback_data.split('_')[1]
    
        bot.delete_message(callback.message.chat.id, callback.message.message_id)
    
        with open(morning_azkars.MORNING_AZKAR[num]['photo'], 'rb') as photo:
            nav_markup = main_keybords.get_nav_markup('утренний', num, 16)
        
            bot.send_photo(
                chat_id=callback.message.chat.id,
                photo=photo,
                caption=morning_azkars.MORNING_AZKAR[num]['text'],
                reply_markup=nav_markup,
                parse_mode='HTML'
            )

    elif callback_data.startswith('вечерний_'):
        num = callback_data.split('_')[1]
    
        bot.delete_message(callback.message.chat.id, callback.message.message_id)
    
        with open(evening_azkars.EVENING_AZKAR[num]['photo'], 'rb') as photo:
            nav_markup = main_keybords.get_nav_markup('вечерний', num, 16)
        
            bot.send_photo(
                chat_id=callback.message.chat.id,
                photo=photo,
                caption=evening_azkars.EVENING_AZKAR[num]['text'],
                reply_markup=nav_markup,
                parse_mode='HTML'
        )

    elif callback_data.startswith('посленамаза_'):
        num = callback_data.split('_')[1]
    
        bot.delete_message(callback.message.chat.id, callback.message.message_id)
    
        with open(after_prayer_azkars.AFTER_PRAYER_AZKAR[num]['photo'], 'rb') as photo:
            nav_markup = main_keybords.get_nav_markup('посленамаза', num, 10)
        
            bot.send_photo(
                chat_id=callback.message.chat.id,
                photo=photo,
                caption=after_prayer_azkars.AFTER_PRAYER_AZKAR[num]['text'],
                reply_markup=nav_markup,
                parse_mode='HTML'
                
            )
    elif callback_data == 'ignore':
        # Ничего не делаем, просто игнорируем нажатие
        pass
    else:
        print('ЛОХ')