from telebot import types

main_markup = types.InlineKeyboardMarkup()
azkar_categori = types.InlineKeyboardButton('Азкары', callback_data='Азкары')
dua_category = types.InlineKeyboardButton('Другие дуа', callback_data='Дуа')

main_markup.add(azkar_categori)
main_markup.add(dua_category)

# -------------------------------------------------------------------------------------------------------------

# ЛИСТ ВЫБОРА УТРЕННЕГО АЗКАРА



morning_azkar_list = types.InlineKeyboardMarkup()
morning_1 = types.InlineKeyboardButton('01', callback_data='утренний_01')
morning_2 = types.InlineKeyboardButton('02', callback_data='утренний_02')
morning_3 = types.InlineKeyboardButton('03', callback_data='утренний_03')
morning_4 = types.InlineKeyboardButton('04', callback_data='утренний_04')
morning_5 = types.InlineKeyboardButton('05', callback_data='утренний_05')
morning_6 = types.InlineKeyboardButton('06', callback_data='утренний_06')
morning_7 = types.InlineKeyboardButton('07', callback_data='утренний_07')
morning_8 = types.InlineKeyboardButton('08', callback_data='утренний_08')
morning_9 = types.InlineKeyboardButton('09', callback_data='утренний_09')
morning_10 = types.InlineKeyboardButton('10', callback_data='утренний_10')
morning_11 = types.InlineKeyboardButton('11', callback_data='утренний_11')
morning_12 = types.InlineKeyboardButton('12', callback_data='утренний_12')
morning_13 = types.InlineKeyboardButton('13', callback_data='утренний_13')
morning_14 = types.InlineKeyboardButton('14', callback_data='утренний_14')
morning_15 = types.InlineKeyboardButton('15', callback_data='утренний_15')
morning_16 = types.InlineKeyboardButton('16', callback_data='утренний_16')
azkar_categori = types.InlineKeyboardButton('Назад', callback_data='Азкары')
menu_btn = types.InlineKeyboardButton('🏠 Главное меню', callback_data='Главное меню')

morning_azkar_list.row(morning_1, morning_2, morning_3, morning_4)
morning_azkar_list.row(morning_5, morning_6, morning_7, morning_8)
morning_azkar_list.row(morning_9, morning_10, morning_11, morning_12)
morning_azkar_list.row(morning_13, morning_14, morning_15, morning_16)
morning_azkar_list.row(azkar_categori)
morning_azkar_list.row(menu_btn)

# КЛАВИАТУРА ДЛЯ С КНОПКАМИ КОТОРЫЙ ВЫВОДИТСЯ С УТРЕННИМИ АЗКАРАМИ
morning_azkar_back_markup = types.InlineKeyboardMarkup()
morning_azkar = types.InlineKeyboardButton('Назад', callback_data='Утренние')
morning_azkar_back_markup.add(morning_azkar)
morning_azkar_back_markup.add(menu_btn)
# КЛАВИАТУРА ДЛЯ С КНОПКАМИ КОТОРЫЙ ВЫВОДИТСЯ С УТРЕННИМИ АЗКАРАМИ


# ЛИСТ ВЫБОРА УТРЕННЕГО АЗКАРА
# -------------------------------------------------------------------------------------------------------------
# ЛИСТ ВЫБОРА ВЕЧЕРНЕГО АЗКАРА

evening_azkar_list = types.InlineKeyboardMarkup()
evening_1 = types.InlineKeyboardButton('01', callback_data='вечерний_01')
evening_2 = types.InlineKeyboardButton('02', callback_data='вечерний_02')
evening_3 = types.InlineKeyboardButton('03', callback_data='вечерний_03')
evening_4 = types.InlineKeyboardButton('04', callback_data='вечерний_04')
evening_5 = types.InlineKeyboardButton('05', callback_data='вечерний_05')
evening_6 = types.InlineKeyboardButton('06', callback_data='вечерний_06')
evening_7 = types.InlineKeyboardButton('07', callback_data='вечерний_07')
evening_8 = types.InlineKeyboardButton('08', callback_data='вечерний_08')
evening_9 = types.InlineKeyboardButton('09', callback_data='вечерний_09')
evening_10 = types.InlineKeyboardButton('10', callback_data='вечерний_10')
evening_11 = types.InlineKeyboardButton('11', callback_data='вечерний_11')
evening_12 = types.InlineKeyboardButton('12', callback_data='вечерний_12')
evening_13 = types.InlineKeyboardButton('13', callback_data='вечерний_13')
evening_14 = types.InlineKeyboardButton('14', callback_data='вечерний_14')
evening_15 = types.InlineKeyboardButton('15', callback_data='вечерний_15')
evening_16 = types.InlineKeyboardButton('16', callback_data='вечерний_16')

evening_azkar_list.row(evening_1, evening_2, evening_3, evening_4)
evening_azkar_list.row(evening_5, evening_6, evening_7, evening_8)
evening_azkar_list.row(evening_9, evening_10, evening_11, evening_12)
evening_azkar_list.row(evening_13, evening_14, evening_15, evening_16)
evening_azkar_list.row(azkar_categori)
evening_azkar_list.row(menu_btn)

evening_azkar_back_markup = types.InlineKeyboardMarkup()
evening_azkar = types.InlineKeyboardButton('Назад', callback_data='Вечерние')
evening_azkar_back_markup.add(evening_azkar)
evening_azkar_back_markup.add(menu_btn)

# ЛИСТ ВЫБОРА ВЕЧЕРНЕГО АЗКАРА
# -------------------------------------------------------------------------------------------------------------
# ЛИСТ ВЫБОРА АЗКАРА ПОСЛЕ НАМАЗА

after_prayer_azkar_list = types.InlineKeyboardMarkup()
after_prayer_01 = types.InlineKeyboardButton('01', callback_data='посленамаза_01')
after_prayer_02 = types.InlineKeyboardButton('02', callback_data='посленамаза_02')
after_prayer_03 = types.InlineKeyboardButton('03', callback_data='посленамаза_03')
after_prayer_04 = types.InlineKeyboardButton('04', callback_data='посленамаза_04')
after_prayer_05 = types.InlineKeyboardButton('05', callback_data='посленамаза_05')
after_prayer_06 = types.InlineKeyboardButton('06', callback_data='посленамаза_06')
after_prayer_07 = types.InlineKeyboardButton('07', callback_data='посленамаза_07')
after_prayer_08 = types.InlineKeyboardButton('08', callback_data='посленамаза_08')
after_prayer_09 = types.InlineKeyboardButton('09', callback_data='посленамаза_09')
after_prayer_10 = types.InlineKeyboardButton('10', callback_data='посленамаза_10')

after_prayer_azkar_list.row(after_prayer_01, after_prayer_02, after_prayer_03, after_prayer_04)
after_prayer_azkar_list.row(after_prayer_05, after_prayer_06, after_prayer_07, after_prayer_08)
after_prayer_azkar_list.row(after_prayer_09, after_prayer_10)
after_prayer_azkar_list.row(azkar_categori)
after_prayer_azkar_list.row(menu_btn)

after_prayer_azkar_back_markup = types.InlineKeyboardMarkup()
after_prayer_azkar = types.InlineKeyboardButton('Назад', callback_data='посленамаза')
after_prayer_azkar_back_markup.add(after_prayer_azkar)
after_prayer_azkar_back_markup.add(menu_btn)

# ЛИСТ ВЫБОРА АЗКАРА ПОСЛЕ НАМАЗА
# -------------------------------------------------------------------------------------------------------------
# МЕНЮ ВЫБОРА АЗКАРА

azkar_menu_markup = types.InlineKeyboardMarkup()
morning_azkar = types.InlineKeyboardButton('Утренние Азкары', callback_data='Утренние')
evening_azkar = types.InlineKeyboardButton('Вечерние Азкары', callback_data='Вечерние')
namaz_azkar = types.InlineKeyboardButton('После намаза', callback_data='посленамаза')
main_menu_button = types.InlineKeyboardButton('Назад', callback_data='Главное меню')
azkar_menu_markup.add(morning_azkar)
azkar_menu_markup.add(evening_azkar)
azkar_menu_markup.add(namaz_azkar)
azkar_menu_markup.add(main_menu_button)
# МЕНЮ ВЫБОРА АЗКАРА

def get_nav_markup(category, current_num, total_count):
    markup = types.InlineKeyboardMarkup(row_width=3)
    current = int(current_num)
    
    # Создаём список для кнопок в одном ряду
    nav_buttons = []
    
    # Стрелка НАЗАД (◀)
    if current > 1:
        prev_num = f"{current - 1:02d}"
        prev_btn = types.InlineKeyboardButton('◀', callback_data=f'{category}_{prev_num}')
        nav_buttons.append(prev_btn)
    
    # НЕАКТИВНАЯ КНОПКА С НОМЕРОМ (просто текст, ничего не делает)
    counter_btn = types.InlineKeyboardButton(f'{current_num}', callback_data='ignore')
    nav_buttons.append(counter_btn)
    
    # Стрелка ВПЕРЁД (▶)
    if current < total_count:
        next_num = f"{current + 1:02d}"
        next_btn = types.InlineKeyboardButton('▶', callback_data=f'{category}_{next_num}')
        nav_buttons.append(next_btn)
    
    # Добавляем все три кнопки в одну строку
    markup.row(*nav_buttons)
    
    # Кнопка "Назад" (в список) - отдельная строка
    back_btn = types.InlineKeyboardButton('📋 Назад', callback_data=get_back_callback(category))
    markup.add(back_btn)
    
    # Кнопка "Главное меню" - отдельная строка
    menu_btn = types.InlineKeyboardButton('🏠 Главное меню', callback_data='Главное меню')
    markup.add(menu_btn)
    
    return markup


def get_back_callback(category):
    if category == 'утренний':
        return 'Утренние'
    elif category == 'вечерний':
        return 'Вечерние'
    elif category == 'посленамаза':
        return 'посленамаза'
    return 'Азкары'