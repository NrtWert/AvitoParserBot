import setproctitle
setproctitle.setproctitle('AvitoParsBot')

from telebot import TeleBot, types
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('BOT_TOKEN')
if not TOKEN:
    raise RuntimeError('BOT_TOKEN is not set. Copy .env.example to .env and fill it in.')

admin_ids = [int(x) for x in os.getenv('ADMIN_IDS', '').split(',') if x.strip()]
bot = TeleBot(TOKEN)

import json
ALLPATH = os.path.dirname(os.path.realpath(__file__))
PATHDB = os.getenv('DB_PATH', os.path.join(ALLPATH, 'users.db'))

import sqlite3
db = sqlite3.connect(PATHDB, check_same_thread=False)
cursor = db.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER NOT NULL PRIMARY KEY,
    subscribe_date TEXT,
    subscribe_time TEXT,
    subscribe_phones TEXT,
    select_phones TEXT,
    city TEXT,
    select_prices TEXT,
    status INTEGER,
    referral TEXT,
    referrer INTEGER
)
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS promocodes (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    code TEXT,
    models INTEGER,
    time INTEGER,
    count INTEGER
)
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS buy_orders (
    user_id INTEGER NOT NULL PRIMARY KEY,
    subscribe TEXT
)
''')

from cities import abbr as CITYabr, slug_to_abbr

phone_models = {
    'iPhone 16': {
        'standart': ['128гб', '256гб', '512гб'],
        'Plus': ['128гб', '256гб', '512гб'],
        'Pro': ['128гб', '256гб', '512гб', '1024гб'],
        'Pro Max': ['256гб', '512гб', '1024гб']
    },
    "iPhone 15": {
        'standart': ['128гб', '256гб', '512гб'],
        'Plus': ['128гб', '256гб', '512гб'],
        'Pro': ['128гб', '256гб', '512гб', '1024гб'],
        'Pro Max': ['128гб', '256гб', '512гб', '1024гб']
    },
    'iPhone 14': {
        'standart': ['128гб', '256гб', '512гб'],
        'Plus': ['128гб', '256гб', '512гб'],
        'Pro': ['128гб', '256гб', '512гб', '1024гб'],
        'Pro Max': ['128гб', '256гб', '512гб', '1024гб']
    },
    "iPhone 13": {
        'standart': ['128гб', '256гб', '512гб'],
        'mini': ['128гб', '256гб', '512гб'],
        'Pro': ['128гб', '256гб', '512гб', '1024гб'],
        'Pro Max': ['128гб', '256гб', '512гб', '1024гб']
    },
    "iPhone 12": {
        'standart': ['64гб', '128гб', '256гб'],
        'mini': ['64гб', '128гб', '256гб'],
        'Pro': ['128гб', '256гб', '512гб'],
        'Pro Max': ['128гб', '256гб', '512гб']
    },
    "iPhone 11": {
        'standart': ['64гб', '128гб', '256гб'],
        'Pro': ['64гб', '256гб', '512гб'],
        'Pro Max': ['64гб', '256гб', '512гб']
    },
    "iPhone X": {
        'X': ['64гб', '256гб'],
        'Xs': ['64гб', '256гб'],
        'Xs Max': ['64гб', '128гб', '256гб'],
        'XR': ['64гб', '128гб', '256гб']
    },
    "iPhone 8": {
        'standart': ['64гб', '128гб', '256гб'],
        'Plus': ['64гб', '128гб', '256гб']
    },
    "iPhone 7": {
        'standart': ['32гб', '128гб', '256гб'],
        'Plus': ['32гб', '128гб', '256гб']
    },
    "iPhone SE": {
        'standart': ['16гб', '32гб', '64гб', '128гб'],
        '2020': ['64гб', '128гб', '256гб'],
        '2022': ['64гб', '128гб', '256гб']
    }
}
models_all = ['iPhone 16 standart 128гб', 'iPhone 16 standart 256гб', 'iPhone 16 standart 512гб', 'iPhone 16 Plus 128гб', 'iPhone 16 Plus 256гб', 'iPhone 16 Plus 512гб', 'iPhone 16 Pro 128гб', 'iPhone 16 Pro 256гб', 'iPhone 16 Pro 512гб', 'iPhone 16 Pro 1024гб', 'iPhone 16 Pro Max 256гб', 'iPhone 16 Pro Max 512гб', 'iPhone 16 Pro Max 1024гб', 'iPhone 15 standart 128гб', 'iPhone 15 standart 256гб', 'iPhone 15 standart 512гб', 'iPhone 15 Plus 128гб', 'iPhone 15 Plus 256гб', 'iPhone 15 Plus 512гб', 'iPhone 15 Pro 128гб', 'iPhone 15 Pro 256гб', 'iPhone 15 Pro 512гб', 'iPhone 15 Pro 1024гб', 'iPhone 15 Pro Max 128гб', 'iPhone 15 Pro Max 256гб', 'iPhone 15 Pro Max 512гб', 'iPhone 15 Pro Max 1024гб', 'iPhone 14 standart 128гб', 'iPhone 14 standart 256гб', 'iPhone 14 standart 512гб', 'iPhone 14 Plus 128гб', 'iPhone 14 Plus 256гб', 'iPhone 14 Plus 512гб', 'iPhone 14 Pro 128гб', 'iPhone 14 Pro 256гб', 'iPhone 14 Pro 512гб', 'iPhone 14 Pro 1024гб', 'iPhone 14 Pro Max 128гб', 'iPhone 14 Pro Max 256гб', 'iPhone 14 Pro Max 512гб', 'iPhone 14 Pro Max 1024гб', 'iPhone 13 standart 128гб', 'iPhone 13 standart 256гб', 'iPhone 13 standart 512гб', 'iPhone 13 mini 128гб', 'iPhone 13 mini 256гб', 'iPhone 13 mini 512гб', 'iPhone 13 Pro 128гб', 'iPhone 13 Pro 256гб', 'iPhone 13 Pro 512гб', 'iPhone 13 Pro 1024гб', 'iPhone 13 Pro Max 128гб', 'iPhone 13 Pro Max 256гб', 'iPhone 13 Pro Max 512гб', 'iPhone 13 Pro Max 1024гб', 'iPhone 12 standart 64гб', 'iPhone 12 standart 128гб', 'iPhone 12 standart 256гб', 'iPhone 12 mini 64гб', 'iPhone 12 mini 128гб', 'iPhone 12 mini 256гб', 'iPhone 12 Pro 128гб', 'iPhone 12 Pro 256гб', 'iPhone 12 Pro 512гб', 'iPhone 12 Pro Max 128гб', 'iPhone 12 Pro Max 256гб', 'iPhone 12 Pro Max 512гб', 'iPhone 11 standart 64гб', 'iPhone 11 standart 128гб', 'iPhone 11 standart 256гб', 'iPhone 11 Pro 64гб', 'iPhone 11 Pro 256гб', 'iPhone 11 Pro 512гб', 'iPhone 11 Pro Max 64гб', 'iPhone 11 Pro Max 256гб', 'iPhone 11 Pro Max 512гб', 'iPhone X X 64гб', 'iPhone X X 256гб', 'iPhone X Xs 64гб', 'iPhone X Xs 256гб', 'iPhone X Xs Max 64гб', 'iPhone X Xs Max 128гб', 'iPhone X Xs Max 256гб', 'iPhone X XR 64гб', 'iPhone X XR 128гб', 'iPhone X XR 256гб', 'iPhone 8 standart 64гб', 'iPhone 8 standart 128гб', 'iPhone 8 standart 256гб', 'iPhone 8 Plus 64гб', 'iPhone 8 Plus 128гб', 'iPhone 8 Plus 256гб', 'iPhone 7 standart 32гб', 'iPhone 7 standart 128гб', 'iPhone 7 standart 256гб', 'iPhone 7 Plus 32гб', 'iPhone 7 Plus 128гб', 'iPhone 7 Plus 256гб', 'iPhone SE standart 16гб', 'iPhone SE standart 32гб', 'iPhone SE standart 64гб', 'iPhone SE standart 128гб', 'iPhone SE 2020 64гб', 'iPhone SE 2020 128гб', 'iPhone SE 2020 256гб', 'iPhone SE 2022 64гб', 'iPhone SE 2022 128гб', 'iPhone SE 2022 256гб']
prices_all = {
    'Выбрать колличество устройств': ["Неделя: 250р", "Месяц: 800р", "2 месяца: 1400р", "3 месяца: 2000р", "6 месяцев: 4000р", "12 месяцев: 7000р"],
    'Безлимит (все устройства)': ["Неделя: 5000р", "Месяц: 15000р"]
}
prices_times = {
    'неделя': 7,
    'месяц': 30,
    'месяца': 30,
    'месяцев': 30
}
oknch = {
    '1': 'модель',
    '2': 'модели',
    '3': 'модели',
    '4': 'модели',
    '5': 'моделей',
    '6': 'моделей',
    '7': 'моделей',
    '8': 'моделей',
    '9': 'моделей',
    '0': 'моделей'
}


def gen_start_keyboard(uid):
    cursor.execute(f"SELECT status FROM users WHERE user_id = {uid}")
    status = cursor.fetchone()[0]
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Выбрать модели')
    markup.add('Цены', 'Профиль')
    if status == 0:
        markup.add('Начать поиск')
    if status == 1:
        markup.add('Остановить поиск')
    markup.add('Поддержка')
    if uid in admin_ids:
        markup.add('Открыть админ панель')
    return markup


@bot.message_handler(func=lambda message: message.text == 'Поддержка')
def support(message):
    uid = message.from_user.id
    bot.send_message(uid, 'Поддержка: напишите администратору бота.', reply_markup=gen_start_keyboard(uid))


@bot.message_handler(func=lambda message: message.text == 'Начать поиск')
def start_parsing(message):
    uid = message.from_user.id
    cursor.execute(f"SELECT subscribe_phones, select_phones FROM users WHERE user_id = {uid}")
    data = cursor.fetchone()
    sphones = data[0].split('|')
    select_phones = len(data[1].split('|'))
    phones = sum([int(i) for i in data[0].split('|')])
    if select_phones == 0:
        bot.send_message(uid, 'Вы не выбрали ни одной модели', reply_markup=gen_start_keyboard(uid))
    elif phones >= select_phones or '00' in sphones:
        cursor.execute(f"UPDATE users SET status = 1 WHERE user_id = {uid}")
        db.commit()
        bot.send_message(uid, 'Поиск запущен, вам будут приходить уведомления о новых объявлениях в Авито', reply_markup=gen_start_keyboard(uid))
    else:
        bot.send_message(uid, 'Выбрано больше моделей, чем в подписке', reply_markup=gen_start_keyboard(uid))


@bot.message_handler(func=lambda message: message.text == 'Остановить поиск')
def stop_parsing(message):
    uid = message.from_user.id
    cursor.execute(f"UPDATE users SET status = 0 WHERE user_id = {uid}")
    db.commit()
    bot.send_message(uid, 'Поиск остановлен', reply_markup=gen_start_keyboard(uid))


@bot.message_handler(commands=['start'])
def start(message):
    uid = message.from_user.id
    ids = cursor.execute(f"SELECT * FROM users WHERE user_id = {uid}")
    if ids.fetchone() == None:
        refferal_id = False
        try:
            refferal_id = message.text.split()[1]
            cursor.execute(f"SELECT referral FROM users WHERE user_id = {refferal_id}")
            referral = cursor.fetchone()[0]
            if referral == None:
                js = {
                    'total': 1,
                    'bought': 0,
                    'average_purchase': 0,
                    'all_purchase': 0,
                    'referral_purchases': []
                }
                cursor.execute(f"UPDATE users SET referral = '{json.dumps(js)}' WHERE user_id = {refferal_id}")
                db.commit()
            else:
                js = json.loads(referral)
                js['total'] += 1
                cursor.execute(f"UPDATE users SET referral = '{json.dumps(js)}' WHERE user_id = {refferal_id}")
                db.commit()
        except:
            pass
        cmarkup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        for c in CITYabr.keys():
            cmarkup.add(c)
        bot.send_message(uid, 'Выберите город', reply_markup=cmarkup)
        bot.register_next_step_handler(message, start_select_city, uid, 'insert', refferal_id)
    else:
        bot.send_message(uid, 'Привет, я бот, который поможет тебе получать уведомления о новых объявлениях в Авито', reply_markup=gen_start_keyboard(uid))

def start_select_city(message, uid, st, referrer=False):
    if message.text in CITYabr.keys():
        city = CITYabr[message.text]
        if st == 'insert':
            if referrer == False:
                cursor.execute(f"INSERT INTO users (user_id, subscribe_date, subscribe_time, subscribe_phones, city, status, select_prices, select_phones, referrer) VALUES ({uid}, '0', '0', '0', '{city}', 0, '', '', 0)")
            else:
                cursor.execute(f"INSERT INTO users (user_id, subscribe_date, subscribe_time, subscribe_phones, city, status, select_prices, select_phones, referrer) VALUES ({uid}, '0', '0', '0', '{city}', 0, '', '', {referrer})")
            db.commit()
        elif st == 'update':
            cursor.execute(f"UPDATE users SET city = '{city}' WHERE user_id = {uid}")
            db.commit()
        markup = gen_start_keyboard(uid)
        if st == 'insert':
            bot.send_message(message.chat.id, 'Вы успешно зарегистрировались', reply_markup=markup)
        elif st == 'update':
            bot.send_message(message.chat.id, 'Вы успешно изменили город', reply_markup=markup)
    else:
        cmarkup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        cmarkup.add(CITYabr.keys())
        bot.send_message(message.chat.id, 'Выберите город', reply_markup=cmarkup)
        bot.register_next_step_handler(message, start_select_city, uid)


@bot.message_handler(func=lambda message: message.text == "Открыть админ панель" and message.from_user.id in admin_ids)
def admin_panel(message):
    uid = message.from_user.id
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Промокоды')
    markup.add('Добавить промокод', 'Удалить промокод')
    markup.add('Запросы на оплату')
    markup.add('В главное меню')
    markup.add('Добавить все модели в список парсинга')
    markup.add('Удалить все модели из списка парсинга')
    bot.send_message(message.chat.id, 'Выберите действие', reply_markup=markup)
    bot.register_next_step_handler(message, admin_panel1, uid)

def admin_panel1(message, uid):
    if message.text == 'В главное меню':
        bot.send_message(uid, 'Выберите действие', reply_markup=gen_start_keyboard(uid))
    elif message.text == 'Промокоды':
        cursor.execute(f"SELECT code, models, time, count FROM promocodes")
        data = cursor.fetchall()
        msg = ['Промокоды:']
        for row in data:
            models = 'бесконечно' if row[1] == 0 else str(row[1])
            time = str(row[2])
            count = str(row[3])
            msg.append(f'{row[0]}|модели: {models}|дней: {time}|кол-во: {count}')
        bot.send_message(uid, '\n'.join(msg), reply_markup=gen_start_keyboard(uid))
    elif message.text == 'Добавить промокод':
        bot.send_message(uid, 'Введите промокод', reply_markup=types.ReplyKeyboardRemove())
        bot.register_next_step_handler(message, add_promo, uid)
    elif message.text == 'Удалить промокод':
        cursor.execute(f"SELECT code, models, time, count FROM promocodes")
        data = cursor.fetchall()
        msg = ['Промокоды:']
        ddt = []
        for row in data:
            models = 'бесконечно' if row[1] == 0 else str(row[1])
            time = str(row[2])
            count = str(row[3])
            msg.append(f'{data.index(row) + 1}) {row[0]}|модели: {models}|дней: {time}|кол-во: {count}')
            ddt.append(row[0])
        bot.send_message(uid, '\n'.join(msg))
        bot.send_message(uid, 'Введите номер промокода, который хотите удалить', reply_markup=types.ReplyKeyboardRemove())
        bot.register_next_step_handler(message, del_promo, uid, ddt)
    elif message.text == 'Запросы на оплату':
        cursor.execute(f"SELECT user_id, subscribe FROM buy_orders")
        data = cursor.fetchall()
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        if len(data) != 0:
            for i in range(len(data)):
                markup.add(f'Заказ #{i + 1}')
            markup.add('В главное меню')
            bot.send_message(uid, 'Выберите запрос на оплату', reply_markup=markup)
            bot.register_next_step_handler(message, buy_orders_check, uid, data)
        else:
            bot.send_message(uid, 'Заказов нет', reply_markup=gen_start_keyboard(uid))
    elif message.text == 'Добавить все модели в список парсинга':
        prcs = ['0-1000000' for i in range(len(models_all))]
        cursor.execute(f"UPDATE users SET select_phones = '{'|'.join(models_all)}', select_prices = '{'|'.join(prcs)}' WHERE user_id = {uid}")
        db.commit()
        bot.send_message(uid, 'Все модели добавлены', reply_markup=gen_start_keyboard(uid))
    elif message.text == 'Удалить все модели из списка парсинга':
        cursor.execute(f"UPDATE users SET select_phones = NULL, select_prices = NULL WHERE user_id = {uid}")
        db.commit()
        bot.send_message(uid, 'Все модели удалены', reply_markup=gen_start_keyboard(uid))

def buy_orders_check(message, uid, data):
    if message.text == 'В главное меню':
        bot.send_message(uid, 'Выберите действие', reply_markup=gen_start_keyboard(uid))
    else:
        try:
            ord_id = int(message.text.split('#')[1]) - 1
            if ord_id >= 0 and ord_id < len(data):
                ord = data[ord_id]
                markup = types.InlineKeyboardMarkup()
                markup.add(types.InlineKeyboardButton(text='Подробнее', callback_data=f"ALLINFORD"))
                bot.send_message(uid, f"Заявка #{ord_id + 1}\nID: {ord[0]}\nТариф: {ord[1]}", reply_markup=markup)
                bot.send_message(uid, 'Выберите действие', reply_markup=gen_start_keyboard(uid))
            else:
                bot.send_message(uid, 'Ошибка', reply_markup=gen_start_keyboard(uid))
        except:
            bot.send_message(uid, 'Ошибка', reply_markup=gen_start_keyboard(uid))

def del_promo(message, uid, ddt):
    try:
        num = int(message.text)
        promo = ddt[num - 1]
        cursor.execute(f"SELECT id FROM promocodes WHERE code = '{promo}'")
        prid = cursor.fetchone()[0]
        cursor.execute(f"DELETE FROM promocodes WHERE id = '{prid}'")
        db.commit()
        bot.send_message(uid, 'Промокод успешно удален', reply_markup=gen_start_keyboard(uid))
    except:
        bot.send_message(uid, 'Ошибка', reply_markup=gen_start_keyboard(uid))

def add_promo(message, uid):
    promo = message.text
    cursor.execute(f"SELECT code FROM promocodes")
    data = [i[0] for i in cursor.fetchall()]
    if promo not in data:
        bot.send_message(uid, 'Введите колличество моделей')
        bot.register_next_step_handler(message, add_promo1, uid, promo)
    else:
        bot.send_message(uid, 'Такой промокод уже существует', reply_markup=gen_start_keyboard(uid))

def add_promo1(message, uid, promo):
    models = message.text
    try:
        models = int(models)
        bot.send_message(uid, 'Введите колличество дней')
        bot.register_next_step_handler(message, add_promo1_2, uid, promo, models)
    except:
        bot.send_message(uid, 'Ошибка', reply_markup=gen_start_keyboard(uid))

def add_promo1_2(message, uid, promo, models):
    time = message.text
    try:
        time = int(time)
        bot.send_message(uid, 'Введите колличество использований')
        bot.register_next_step_handler(message, add_promo2, uid, promo, models, time)
    except:
        bot.send_message(uid, 'Ошибка', reply_markup=gen_start_keyboard(uid))

def add_promo2(message, uid, promo, models, time):
    count = message.text
    try:
        count = int(count)
        cursor.execute(f"INSERT INTO promocodes (code, models, time, count) VALUES ('{promo}', {models}, {time}, {count})")
        db.commit()
        bot.send_message(uid, 'Промокод успешно добавлен', reply_markup=gen_start_keyboard(uid))
    except:
        bot.send_message(uid, 'Ошибка', reply_markup=gen_start_keyboard(uid))


@bot.message_handler(func=lambda message: message.text == 'Выбрать модели')
def choose_model1(message):
    uid = message.from_user.id
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    cursor.execute(f"SELECT select_phones FROM users WHERE user_id = {uid}")
    select_phones = str(cursor.fetchone()[0]).split('|')
    for model in phone_models:
        model_name = model
        for phone in select_phones:
            if phone.startswith(model):
                model_name = model + ' ✅'
                break
        markup.add(model_name)
    bot.send_message(message.chat.id, 'Выберите модель', reply_markup=markup)
    bot.register_next_step_handler(message, choose_model2, uid, select_phones)

def choose_model2(message, uid, select_phones):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    model = message.text.strip('✅').strip()
    if model in phone_models:
        for prefix in phone_models[model]:
            prefix_name = prefix
            for phone in select_phones:
                if phone.startswith(model + ' ' + prefix):
                    prefix_name = prefix + ' ✅'
                    break
            markup.add(prefix_name)
        bot.send_message(message.chat.id, 'Выберите версию', reply_markup=markup)
        bot.register_next_step_handler(message, choose_model3, uid, model, select_phones)
    else:
        bot.send_message(uid, 'Такой модели нет', reply_markup=gen_start_keyboard(uid))

def choose_model3(message, uid, model, select_phones):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    prefix = message.text.strip('✅').strip()
    if prefix in phone_models[model]:
        modela = model + ' ' + prefix
        for mem in phone_models[model][prefix]:
            mem_name = mem
            for phone in select_phones:
                if phone.startswith(modela + ' ' + mem):
                    mem_name = mem + ' ✅'
                    break
            markup.add(mem_name)
        bot.send_message(message.chat.id, 'Выберите объем памяти', reply_markup=markup)
        bot.register_next_step_handler(message, choose_model4, uid, modela, model, prefix, select_phones)
    else:
        bot.send_message(uid, 'Такой модели нет', reply_markup=gen_start_keyboard(uid))

def choose_model4(message, uid, modela, model, prefix, select_phones):
    mem = message.text.strip('✅').strip()
    if mem in phone_models[model][prefix]:
        modela = modela + ' ' + mem
        if modela not in select_phones:
            cursor.execute(f"UPDATE users SET select_phones = '{('|'.join(select_phones) + '|' + modela).strip('|')}' WHERE user_id = {uid}")
            db.commit()
            cursor.execute(f"SELECT select_prices FROM users WHERE user_id = {uid}")
            prices = cursor.fetchone()[0]
            cursor.execute(f"UPDATE users SET select_prices = '{(prices + '|' + '0-1000000').strip('|')}' WHERE user_id = {uid}")
            db.commit()
        cursor.execute(f"SELECT subscribe_phones, select_phones, status FROM users WHERE user_id = {uid}")
        data = cursor.fetchone()
        sphones = data[0].split('|')
        select_phones = len(data[1].split('|'))
        phones = sum([int(i) for i in data[0].split('|')])
        if (phones >= select_phones or '00' in sphones) or data[-1] == 0:
            markup = gen_start_keyboard(uid)
            bot.send_message(uid, 'Модель сохранена', reply_markup=markup)
        else:
            cursor.execute(f"UPDATE users SET status = 0 WHERE user_id = {uid}")
            db.commit()
            bot.send_message(uid, 'Поиск остановлен\nВыбраное моделей больше, чем куплено в подписке', reply_markup=gen_start_keyboard(uid))
    else:
        bot.send_message(uid, 'Такой модели нет', reply_markup=gen_start_keyboard(uid))


@bot.message_handler(func=lambda message: message.text == 'Профиль')
def profile(message):
    uid = message.from_user.id
    msg = ''
    cursor.execute(f"SELECT * FROM users WHERE user_id = {uid}")
    data = cursor.fetchone()
    for i in CITYabr.items():
        if i[1] == data[5]:
            msg += f"Город: {i[0]}\n"
            break
    if data[2] == '0':
        sub = "нет"
    else:
        sub = ''
        mdsub = data[3].split('|')
        odsub = data[2].split('|')
        for i in range(len(mdsub)):
            sub += f"\nмоделей: {'бесконечно' if mdsub[i] == '00' else mdsub[i]}; остаток дней: {odsub[i]}"
    msg += f"Подписка: {sub}\nРеферальная ссылка: https://t.me/{bot.get_me().username}?start={uid}\nВыбранные модели:\n"
    try:
        models = data[4].split('|')
        prices = data[6].split('|')
        for model in range(len(models)): msg += f"{models[model].replace('standart ', '').replace('X ', '', 1)} | {prices[model]}р\n" if models[model] != '' else 'вы не выбрали ни одной модели'
    except:
        msg += 'Вы не выбрали ни одной модели\n'
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Купить подписку')
    markup.add('Изменить город', 'Удалить модели')
    markup.add('Ввести промокод')
    markup.add('В главное меню')
    bot.send_message(uid, msg, reply_markup=markup)
    bot.register_next_step_handler(message, profile1, uid)

def profile1(message, uid):
    if message.text == 'Изменить город':
        cmarkup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        for c in CITYabr.keys():
            cmarkup.add(c)
        bot.send_message(uid, 'Выберите город', reply_markup=cmarkup)
        bot.register_next_step_handler(message, start_select_city, uid, 'update')
    elif message.text == 'В главное меню':
        markup = gen_start_keyboard(uid)
        bot.send_message(uid, 'Выберите действие', reply_markup=markup)
    elif message.text == 'Ввести промокод':
        bot.send_message(uid, 'Введите промокод', reply_markup=types.ReplyKeyboardRemove())
        bot.register_next_step_handler(message, promocode, uid)
    elif message.text == 'Купить подписку':
        cursor.execute(f"SELECT user_id FROM buy_orders")
        data = [i[0] for i in cursor.fetchall()]
        if uid not in data:
            cursor.execute(f"SELECT subscribe_phones FROM users WHERE user_id = {uid}")
            tm = cursor.fetchone()[0].split('|')
            if '00' not in tm:
                markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
                for typ in prices_all:
                    markup.add(typ)
                bot.send_message(uid, 'Выберите тариф', reply_markup=markup)
                bot.register_next_step_handler(message, buy_sub, uid)
            else:
                bot.send_message(uid, 'У вас уже есть безлимитная подписка', reply_markup=gen_start_keyboard(uid))
        else:
            bot.send_message(uid, 'Ваша заявка уже на рассмотрении', reply_markup=gen_start_keyboard(uid))
    elif message.text == 'Удалить модели':
        cursor.execute(f"SELECT select_phones FROM users WHERE user_id = {uid}")
        data = cursor.fetchone()
        select_phones = data[0].split('|')
        markup = types.InlineKeyboardMarkup()
        for phone in range(len(select_phones)):
            markup.add(types.InlineKeyboardButton(text=select_phones[phone].replace('standart ', '').replace('X ', '', 1), callback_data=f"DLP|{phone}"))
        bot.send_message(uid, 'Выберите модель, которую хотите удалить', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: str(call.data).startswith('DLP|'))
def del_model(call):
    uid = call.from_user.id
    phone = str(call.data).split('|')[1]
    cursor.execute(f"SELECT select_phones, select_prices FROM users WHERE user_id = {uid}")
    data = cursor.fetchone()
    select_phones = data[0].split('|')
    select_prices = data[1].split('|')
    select_prices.pop(int(phone))
    select_phones.pop(int(phone))
    cursor.execute(f"UPDATE users SET select_phones = '{('|'.join(select_phones)).strip('|')}', select_prices = '{('|'.join(select_prices)).strip('|')}' WHERE user_id = {uid}")
    db.commit()
    bot.edit_message_text(text='Модель успешно удалена', chat_id=uid, message_id=call.message.message_id)
    bot.send_message(uid, 'Выберите действие', reply_markup=gen_start_keyboard(uid))

def promocode(message, uid):
    promo = message.text
    cursor.execute(f"SELECT code FROM promocodes")
    data = cursor.fetchall()
    data = [i[0] for i in data]
    if promo in data:
        cursor.execute(f"SELECT * FROM promocodes WHERE code = '{promo}'")
        data = cursor.fetchone()
        models = '00' if data[2] == 0 else str(data[2])
        time = str(data[3])
        cursor.execute(f"SELECT subscribe_phones, subscribe_time FROM users WHERE user_id = {uid}")
        sub = cursor.fetchone()
        cursor.execute(f"UPDATE users SET subscribe_phones = '{(sub[0] + '|' + models) if not (sub[0] + '|' + models).startswith('0|') else (sub[0] + '|' + models)[2:]}', subscribe_time = '{(sub[1] + '|' + time) if not (sub[1] + '|' + time).startswith('0|') else (sub[1] + '|' + time)[2:]}' WHERE user_id = {uid}") #добавить если 0
        db.commit()
        cursor.execute(f"SELECT id, count FROM promocodes WHERE code = '{promo}'")
        prid = cursor.fetchone()
        if data[4] - 1 == 0:
            cursor.execute(f"DELETE FROM promocodes WHERE id = '{prid[0]}'")
            db.commit()
        else:
            cursor.execute(f"UPDATE promocodes SET count = {prid[1]} - 1 WHERE id = '{prid[0]}'")
            db.commit()
        bot.send_message(uid, 'Промокод успешно введен', reply_markup=gen_start_keyboard(uid))
    else:
        bot.send_message(uid, 'Промокод не найден', reply_markup=gen_start_keyboard(uid))

def buy_sub(message, uid):
    tr = message.text
    if tr in prices_all:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        if tr == 'Безлимит (все устройства)':
            for price in prices_all[tr]:
                markup.add(price)
            bot.send_message(uid, 'Выберите время', reply_markup=markup)
            bot.register_next_step_handler(message, buy_sub1, uid, tr)
        else:
            markup.add("Отмена")
            bot.send_message(uid, 'Выберите колличество устройств (от 1 до 109)', reply_markup=markup)
            bot.register_next_step_handler(message, buy_sub0, uid, tr)
    else:
        markup = gen_start_keyboard(uid)
        bot.send_message(uid, 'Такого тарифа нет', reply_markup=markup)

def buy_sub0(message, uid, tr):
    cl_models = message.text
    try:
        cl_models = int(cl_models)
        if cl_models >= 1 and cl_models <= 109:
            pa = []
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
            for price in prices_all[tr]:
                pr0 = price.split(': ')[0] + ': '
                pr = int(price.split(': ')[1][:-1]) * cl_models
                markup.add(pr0 + str(pr) + 'р')
                pa.append(pr0 + str(pr) + 'р')
            bot.send_message(uid, 'Выберите время', reply_markup=markup)
            tr = f"{cl_models} {oknch[str(cl_models)[-1]]}"
            bot.register_next_step_handler(message, buy_sub1, uid, tr, pa)
        else:
            bot.send_message(uid, "Неверное количество", reply_markup=gen_start_keyboard(uid))
    except:
        if cl_models == "Отмена":
            bot.send_message(uid, "Выберите действие", reply_markup=gen_start_keyboard(uid))
        else:
            bot.send_message(uid, 'Ошибка', reply_markup=gen_start_keyboard(uid))

def buy_sub1(message, uid, tr, pa=list):
    pr = message.text
    sub = tr + '; ' + pr
    appr = False
    try:
        if pr in prices_all[tr]:
            appr = True
    except:
        if pr in pa:
            appr = True
    if appr:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        markup.add('Отправить скрин')
        markup.add('Отмена')
        bot.send_message(uid, f"Выбранный тариф {sub}\nПереведите деньги на 2200700710353805 и отправьте скрин оплаты боту\nНа скрине должно быть видно время оплаты и ваше имя", reply_markup=markup)
        bot.register_next_step_handler(message, buy_sub2, uid, sub)
    else:
        markup = gen_start_keyboard(uid)
        bot.send_message(uid, 'Такого тарифа нет', reply_markup=markup)

def buy_sub2(message, uid, sub):
    if message.text == 'Отправить скрин':
        bot.send_message(uid, 'Отправьте скрин оплаты:', reply_markup=types.ReplyKeyboardRemove())
        bot.register_next_step_handler(message, buy_sub3, uid, sub)
    else:
        markup = gen_start_keyboard(uid)
        bot.send_message(uid, 'Выберите действие', reply_markup=markup)

def buy_sub3(message, uid, sub):
    fileID = message.photo[-1].file_id
    file_info = bot.get_file(fileID)
    downloaded_file = bot.download_file(file_info.file_path)
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Отправить заявку')
    markup.add('Изменить скрин')
    bot.send_photo(uid, downloaded_file, sub, reply_markup=markup)
    bot.register_next_step_handler(message, buy_sub4, uid, sub, downloaded_file)

def buy_sub4(message, uid, sub, downloaded_file):
    if message.text == 'Отправить заявку':
        cursor.execute(f"INSERT INTO buy_orders (user_id, subscribe) VALUES ({uid}, '{sub.lower()}')")
        db.commit()
        with open(f"{ALLPATH}/screenshots/{uid}.jpg", 'wb') as new_file:
            new_file.write(downloaded_file)
        for Auid in admin_ids:
            markup = types.InlineKeyboardMarkup()
            markup.add(types.InlineKeyboardButton(text='Подробнее', callback_data=f"ALLINFORD"))
            bot.send_message(Auid, f"Новая заявка на покупку!\nID: {uid}\nТариф: {sub.lower()}", reply_markup=markup)
        bot.send_message(uid, 'Заявка отправлена', reply_markup=gen_start_keyboard(uid))
    else:
        bot.send_message(uid, 'Отправьте скрин оплаты:', reply_markup=types.ReplyKeyboardRemove())
        bot.register_next_step_handler(message, buy_sub3, uid, sub)


@bot.callback_query_handler(func=lambda call: str(call.data).startswith('ALLINFORD'))
def all_info_for_order(call):
    uid = call.from_user.id
    uidtoappl = call.message.text.split('\n')[1].split(': ')[1]
    sub = call.message.text.split('\n')[2].split(': ')[1]
    price = call.message.text.split('\n')[2].split(': ')[2]
    msg_id = call.message.message_id
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(text='Одобрить ✅', callback_data=f"APLORD"),
        types.InlineKeyboardButton(text='Отклонить ❌', callback_data=f"REJORD")
    )
    with open(f"{ALLPATH}/screenshots/{uidtoappl}.jpg", 'rb') as f:
        bot.edit_message_media(media=types.InputMediaPhoto(f), chat_id=uid, message_id=msg_id)
    bot.edit_message_caption(caption=f'Заявка на покупку\nID: {uidtoappl}\nТариф: {sub}\nЦена: {price}', chat_id=uid, message_id=msg_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: str(call.data).startswith('REJORD'))
def reject_order(call):
    uid = call.from_user.id
    uidtoappl = call.message.caption.split('\n')[1].split(': ')[1]
    text = call.message.caption
    msg_id = call.message.message_id
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add('Назад')
    bot.send_message(uid, 'Напишите причину отклонения:', reply_markup=markup)
    bot.register_next_step_handler(call.message, reject_order1, uid, uidtoappl, text, msg_id, call)

def reject_order1(message, uid, uidtoappl, text, msg_id, call):
    if message.text != 'Назад':
        cursor.execute(f"DELETE FROM buy_orders WHERE user_id = '{uidtoappl}'")
        db.commit()
        os.remove(f"{ALLPATH}/screenshots/{uidtoappl}.jpg")
        bot.edit_message_caption(caption=text + '\n\n Отклонена ❌', chat_id=uid, message_id=msg_id)
        bot.answer_callback_query(callback_query_id=call.id, text='Заявка отклонена')
        bot.send_message(uid, f"Заявка отклонена по причине: {message.text}", reply_markup=gen_start_keyboard(uid), reply_to_message_id=msg_id)
        bot.send_message(uidtoappl, f'Ваша заявка на покупку подписки отклонена\nПричина: {message.text}')
    else:
        bot.send_message(uid, 'Отклонение отменено', reply_markup=gen_start_keyboard(uid))

@bot.callback_query_handler(func=lambda call: str(call.data).startswith('APLORD'))
def approve_order(call):
    uid = call.from_user.id
    uidtoappl = call.message.caption.split('\n')[1].split(': ')[1]
    text = call.message.caption
    sub = text.split('\n')[2].split(': ')[1]
    price = text.split('\n')[3].split(': ')[1]
    msg_id = call.message.message_id
    sub_models = sub.split('; ')[0].split(' ')[0] if sub.split('; ')[0].split(' ')[0].isdigit() else '00'
    if sub.split('; ')[1].split(' ')[0].isdigit():
        sub_time = str(int(sub.split('; ')[1].split(' ')[0]) * prices_times[sub.split('; ')[1].split(' ')[1]])
    else:
        sub_time = str(prices_times[sub.split('; ')[1].split(' ')[0]])
    cursor.execute(f"SELECT subscribe_phones, subscribe_time FROM users WHERE user_id = {uidtoappl}")
    data = cursor.fetchone()
    data0 = data[0].split('|')
    data1 = data[1].split('|')
    try:
        data0.remove('0')
        data1.remove('0')
    except: pass
    cursor.execute(f"UPDATE users SET subscribe_phones = '{('|'.join(data0) + '|' + sub_models).strip('|')}', subscribe_time = '{('|'.join(data1) + '|' + sub_time).strip('|')}' WHERE user_id = {uidtoappl}")
    cursor.execute(f"DELETE FROM buy_orders WHERE user_id = '{uidtoappl}'")
    db.commit()
    try:
        cursor.execute(f"SELECT referrer FROM users WHERE user_id = {uidtoappl}")
        referrer = cursor.fetchone()[0]
        if referrer != 0:
            cursor.execute(f"SELECT referral FROM users WHERE user_id = {referrer}")
            referral = json.loads(cursor.fetchone()[0])
            referral['bought'] += 1
            referral['all_purchase'] += int(price[:-1])
            referral['average_purchase'] = round(referral['all_purchase'] / referral['bought'])
            referral['referral_purchases'].append({'user_id': uidtoappl,'subscribe': sub, 'price': price[:-1]})
            cursor.execute(f"UPDATE users SET referral = '{json.dumps(referral)}' WHERE user_id = {referrer}")
            db.commit()
    except: pass
    os.remove(f"{ALLPATH}/screenshots/{uidtoappl}.jpg")
    bot.edit_message_caption(caption=text + '\n\n Одобрена ✅', chat_id=uid, message_id=msg_id)
    bot.answer_callback_query(callback_query_id=call.id, text='Заявка одобрена')
    bot.send_message(uidtoappl, 'Ваша заявка на покупку подписки одобрена ✅')


@bot.message_handler(func=lambda message: message.text == 'Цены')
def prices(message):
    uid = message.from_user.id
    cursor.execute(f"SELECT select_phones, select_prices FROM users WHERE user_id = {uid}")
    data = cursor.fetchone()
    select_phones = data[0].split('|')
    select_prices = data[1].split('|')
    markup = types.InlineKeyboardMarkup()
    for phone in range(len(select_phones)):
        markup.add(types.InlineKeyboardButton(text=select_phones[phone].replace('standart ', '').replace('X ', '', 1) + ' | ' + select_prices[phone] + 'р', callback_data=f"CHP|{phone}"))
    bot.send_message(uid, 'Выберите модель для которой хотите изменить ценовой диапазон', reply_markup=markup)


@bot.callback_query_handler(func=lambda call: str(call.data).startswith('CHP|'))
def change_price_model(call):
    uid = call.from_user.id
    phone = int(call.data.split('|')[1])
    markup = types.InlineKeyboardMarkup()
    bot.send_message(uid, 'Введите новый диапазон цен\nНапример: 1000-2000', reply_markup=markup)
    bot.register_next_step_handler(call.message, change_price_model1, uid, phone)

def change_price_model1(message, uid, phone):
    data = message.text
    try:
        if data.split('-')[0].isdigit() and data.split('-')[1].isdigit():
            cursor.execute(f"SELECT select_prices FROM users WHERE user_id = {uid}")
            select_prices = cursor.fetchone()[0].split('|')
            select_prices[phone] = data
            cursor.execute(f"UPDATE users SET select_prices = '{'|'.join(select_prices)}' WHERE user_id = {uid}")
            db.commit()
            bot.send_message(uid, 'Цена изменена', reply_markup=gen_start_keyboard(uid))
        else:
            bot.send_message(uid, 'Неверный формат', reply_markup=gen_start_keyboard(uid))
    except:
        bot.send_message(uid, 'Неверный формат', reply_markup=gen_start_keyboard(uid))




from multiprocessing.pool import ThreadPool
from multiprocessing import Process
from parser import AvitoParser
from datetime import datetime
import time
# import shutil
# import pickle


def set_time_sub():
    # код сокращения времени подписки на 1 и записи в файл последнего обновления
    cursor.execute(f"SELECT user_id, subscribe_time, subscribe_phones, select_phones, status FROM users WHERE subscribe_time != '0' AND subscribe_phones != '0'")
    data = cursor.fetchall()
    for user in data:
        sub_time = [str(int(i) - 1) for i in user[1].split('|')]
        sub_phones = user[2].split('|')
        select_phones = len(user[3].split('|'))
        if '0' in sub_time:
            for i in range(sub_time.count('0')):
                ind0 = sub_time.index('0')
                sub_time.pop(ind0)
                sub_phones.pop(ind0)
        if sum([int(i) for i in sub_phones]) >= select_phones or user[4] == 0 or '00' in sub_phones:
            cursor.execute(f"UPDATE users SET subscribe_time = '{('|'.join(sub_time)) if sub_time != [] else '0'}', subscribe_phones = '{('|'.join(sub_phones)) if sub_phones != [] else '0'}' WHERE user_id = {user[0]}")
            db.commit()
        else:
            cursor.execute(f"UPDATE users SET subscribe_time = '{('|'.join(sub_time)) if sub_time != [] else '0'}', subscribe_phones = '{('|'.join(sub_phones)) if sub_phones != [] else '0'}', status = 0 WHERE user_id = {user[0]}")
            db.commit()
            bot.send_message(user[0], 'Поиск остановлен\nВыбраное моделей больше, чем куплено в подписке')

def mailing_prc(data_for_obs):
    for city in data_for_obs.keys():
        if data_for_obs[city] != []:
            pars_phones = []
            pars_phones_prices = []
            pars_phones_urls = []
            for phone in data_for_obs[city]:
                try:
                    cdp = ''
                    path = []
                    appendd = True
                    title = phone[0].lower()
                    for model in phone_models:
                        if model.lower() in title:
                            cdp = model
                            path.append(cdp)
                            appendd = True
                            break
                        else:
                            appendd = False
                    x = 0
                    for typ in list(phone_models[path[0]].keys())[::-1]:
                        if typ.lower() in title:
                            cdp += ' ' + typ
                            path.append(typ)
                            x = 1
                            appendd = True
                            break
                        else:
                            appendd = False
                    if x == 0:
                        cdp += ' ' + 'standart'
                        path.append('standart')
                    for space in phone_models[path[0]][path[1]]:
                        if '1 тб' in title or '1 tb' in title:
                            cdp += ' ' + '1024гб'
                            path.append('1024гб')
                            appendd = True
                            break
                        else:
                            if space[:-2] in title:
                                cdp += ' ' + space
                                path.append(space)
                                appendd = True
                                break
                            else:
                                appendd = False
                    if appendd:
                        pars_phones.append(cdp.strip())
                        pars_phones_prices.append(int(phone[-1][:-4]))
                        pars_phones_urls.append(phone[1])
                except: pass
            print(pars_phones, pars_phones_prices, pars_phones_urls, sep='\n')
            if len(pars_phones) != 0:
                cursor.execute(f"SELECT user_id, select_phones, select_prices FROM users WHERE city = '{city}' AND status = 1")
                users = cursor.fetchall()
                for user in users:
                    uid = user[0]
                    select_phones = user[1].split('|')
                    select_prices = user[2].split('|')
                    for phone in zip(pars_phones, pars_phones_prices, pars_phones_urls):
                        if phone[0] in select_phones:
                            ind = select_phones.index(phone[0])
                            price = [int(i) for i in select_prices[ind].split('-')]
                            if phone[1] >= price[0] and phone[1] <= price[1]:
                                data = {}
                                for dt in data_for_obs[city]:
                                    if dt[1] == phone[2]:
                                        data['title'] = dt[0]
                                        data['url'] = dt[1]
                                        data['price'] = dt[2]
                                        break
                                bot.send_message(uid, f"Новое объявление!\n{data['title']}\nЦена: {data['url']}\nURL: {data['price']}")

def parser_prc():
    Cities = list(CITYabr.values())
    pool = ThreadPool(processes=1)
    time_pool = ThreadPool(processes=1)
    mailing_pool = ThreadPool(processes=1)
    Parser = AvitoParser("ALL")
    # try:
    #     with open('old_data.txt', 'r') as f:
    #         old_data = f.read().split('\n')
    #         old_data = [i.split('|') for i in old_data]
    #     with open('old_datat.txt', 'r') as f:
    #         old_datat = int(f.read())
    #     if time.time() - old_datat >= 600:
    #         old_data = ParserM.get_ads(5) + ParserS.get_ads(5)
    # except:
    old_data = Parser.get_ads(5)
    stp = 0
    avgt = []
    Parser.adaptive_to_U()
    while True:
        if datetime.now().hour == 0:
            if stp == 0:
                time_pool.apply_async(set_time_sub)
                stp = 1
        elif datetime.now().hour != 0:
            stp = 0

        t = time.time()

        prc = pool.apply_async(Parser.get_adsU)
        data = prc.get()
        data_for_obs = {}
        for c in Cities:
            data_for_obs[c] = []
        for ad in data:
            if ad[1] not in old_data:
                ct = slug_to_abbr.get(ad[1].split('/')[3])
                if ct in data_for_obs:
                    data_for_obs[ct].append(ad)
                    old_data.append(ad[1])
            while len(old_data) > 400:
                old_data.pop(0)
            # if len(old_data[ct]) > 250:
            #     del old_data[ct][:50]
        for ct in data_for_obs.keys():
            if data_for_obs[ct] != []:
                mailing_pool.apply_async(mailing_prc, (data_for_obs,))
                break
        # if data_for_obs['MSK'] != [] or data_for_obs['SPB'] != [] or data_for_obs['YRS'] != []:
        #     mailing_pool.apply_async(mailing_prc, (data_for_obs,))
        print(data_for_obs)
        # with open('old_data.txt', 'w') as f:
        #     ll = '\n'.join(['|'.join(y) for y in old_data])
        #     f.write(ll)
        # with open('old_datat.txt', 'w') as f:
        #     f.write(str(time.time()))

        print('------------------------------------')
        t = time.time() - t
        avgt.append(t)
        while len(avgt) > 100: del avgt[0]
        print('Time to pars:', round(t, 3), 'sec')
        print('Time avg:', f'{round(sum(avgt) / len(avgt), 3)}', 'sec')
        print(f'Old data len:', len(old_data))
        # print('Old data len MSK:', len(old_data[0]))
        # print(old_data[0])
        # print('Old data len SPB:', len(old_data[1]))
        # print(old_data[1])
        # print('Old data len YRS:', len(old_data[2]))
        # print(old_data[2])
        print('-----new ads-----')
        for c in Cities:
            print(f"{c}:")
            if data_for_obs[c] != []:
                print(*data_for_obs[c], sep='\n')
            else:
                print(None)
        # print('MSK:')
        # if data_for_obs['MSK'] != []: print(*data_for_obs['MSK'], sep='\n')
        # else: print(None)
        # print('SPB:')
        # if data_for_obs['SPB'] != []: print(*data_for_obs['SPB'], sep='\n')
        # else: print(None)
        # print('YRS:')
        # if data_for_obs['YRS'] != []: print(*data_for_obs['YRS'], sep='\n')
        # else: print(None)
        print('------------------------------------')



if __name__ == '__main__':
    pars_process = Process(target=parser_prc)
    pars_process.start()

    while True:
        try:
            bot.polling(none_stop=True)
        except: pass
