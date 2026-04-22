import time

import telebot
import pandas as pd

pd.options.mode.chained_assignment = None

tifa = telebot.TeleBot('6228719308:AAG-Ebjrd86q0OkqG7uQ-kWu4Q6OntJeOrA')

prs = pd.read_csv('personality.csv')

@tifa.message_handler(commands=['start'])
def start(message):
    tifa.send_message(message.chat.id, "Добро пожаловать в государство в телефоне - Тифу\n"
                                       "Ваш код для авторизации:\n"
                                       f"<b><u>{message.chat.id}</u></b>",
                      parse_mode='html')


@tifa.message_handler(commands=['passport'])
def passport(message):
    tifa.send_message(message.chat.id, f"<b><u>ПАСПОРТ</u></b>\n"
                                       f"<b>ИДЕНТИФИКАТОР:</b> {prs['ИДЕНТИФИКАТОР'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ГРАЖДАНСТВО:</b> {prs['ГРАЖДАНСТВО'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ФАМИЛИЯ:</b> {prs['ФАМИЛИЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ИМЯ:</b> {prs['ИМЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ОТЧЕСТВО:</b> {prs['ОТЧЕСТВО'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ПОЛ:</b> {prs['ПОЛ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ДАТА РОЖДЕНИЯ:</b> {prs['ДАТА РОЖДЕНИЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>МЕСТО РОЖДЕНИЯ:</b> {prs['МЕСТО РОЖДЕНИЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>НАЦИОНАЛЬНОСТЬ:</b> {prs['НАЦИОНАЛЬНОСТЬ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ТИТУЛ:</b> {prs['ТИТУЛ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}",
                      parse_mode='html')


@tifa.message_handler(commands=['home'])
def home(message):
    tifa.send_message(message.chat.id, f"<b><u>МЕСТО ЖИТЕЛЬСТВА</u></b>\n"
                                       f"<b>ГОСУДАРСТВО:</b> {prs['МЕСТО ГОСУДАРСТВО'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ГОРОД:</b> {prs['МЕСТО ГОРОД'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>УЛИЦА:</b> {prs['МЕСТО УЛИЦА'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ДОМ:</b> {prs['МЕСТО ДОМ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ИНДЕКС:</b> {prs['МЕСТО ИНДЕКС'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n",
                      parse_mode='html')


@tifa.message_handler(commands=['work'])
def home(message):
    tifa.send_message(message.chat.id, f"<b><u>РАБОТА</u></b>\n"
                                       f"<b>ОРГАНИЗАЦИЯ:</b> {prs['РАБОТА ОРГАНИЗАЦИЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>ДОЛЖНОСТЬ:</b> {prs['РАБОТА ДОЛЖНОСТЬ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n",
                      parse_mode='html')


@tifa.message_handler(commands=['certificates'])
def home(message):
    tifa.send_message(message.chat.id, f"<b><u>ОТМЕТКИ</u></b>\n"
                                       f"{prs['ОТМЕТКИ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n",
                      parse_mode='html')


@tifa.message_handler(commands=['bank'])
def home(message):
    tifa.send_message(message.chat.id, f"<b><u>БАНК</u></b>\n"
                                       f"<b>КАРТА:</b> {prs['БАНК КАРТА'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n"
                                       f"<b>СЧЕТ:</b> {prs['БАНК СЧЕТ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index][0]}\n",
                      parse_mode='html')


@tifa.message_handler(commands=['sell'])
def sell(message):
    sent = tifa.send_message(message.chat.id, "Введи данные в формате КАРТА СУММА",
                             parse_mode='html')
    tifa.register_next_step_handler(sent, send)


def send(card_info):
    prs.iloc[prs['БАНК КАРТА'][prs['БАНК КАРТА'] == str(card_info.text.split()[0])].index[0]]['БАНК СЧЕТ'] = str(
        round(float(prs.iloc[prs['БАНК КАРТА'][prs['БАНК КАРТА'] == str(card_info.text.split()[0])].index[0]][
                        'БАНК СЧЕТ']) + abs(float(card_info.text.split()[1])), 2))
    prs.iloc[prs['ЦНАП'][prs['ЦНАП'] == str(card_info.chat.id)].index[0]]['БАНК СЧЕТ'] = str(round(
        float(prs.iloc[prs['ЦНАП'][prs['ЦНАП'] == str(card_info.chat.id)].index[0]]['БАНК СЧЕТ']) - abs(
            float(card_info.text.split()[1])), 2))
    prs.to_csv('personality.csv', index=False)
    tifa.send_message(card_info.chat.id, "<b><u>УСПЕШНО ОТПРАВЛЕНО</u></b>\n"
                                         f"<b>ПОЛУЧАТЕЛЬ:</b> {prs['ФАМИЛИЯ'].values[prs['БАНК КАРТА'][prs['БАНК КАРТА'] == str(card_info.text.split()[0])].index[0]]} {prs['ИМЯ'].values[prs['БАНК КАРТА'][prs['БАНК КАРТА'] == str(card_info.text.split()[0])].index[0]]} {prs['ОТЧЕСТВО'].values[prs['БАНК КАРТА'][prs['БАНК КАРТА'] == str(card_info.text.split()[0])].index[0]]}\n"
                                         f"<b>КАРТА:</b> {card_info.text.split()[0]}\n"
                                         f"<b>СУММА:</b> {abs(float(card_info.text.split()[1]))}\n"
                                         f"<b>ТВОЙ СЧЕТ:</b> {prs['БАНК СЧЕТ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(card_info.chat.id)].index][0]}",
                      parse_mode='html')
    tifa.send_message(
        int(prs['ЦНАП'].values[prs['БАНК КАРТА'][prs['БАНК КАРТА'] == str(card_info.text.split()[0])].index[0]]),
        "<b><u>УСПЕШНЫЙ ПЕРЕВОД</u></b>\n"
        f"<b>ОТПРАВИТЕЛЬ:</b> {prs['ФАМИЛИЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(card_info.chat.id)].index][0]} {prs['ИМЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(card_info.chat.id)].index][0]} {prs['ОТЧЕСТВО'].values[prs['ЦНАП'][prs['ЦНАП'] == str(card_info.chat.id)].index][0]}\n"
        f"<b>КАРТА:</b> {prs['БАНК КАРТА'].values[prs['ЦНАП'][prs['ЦНАП'] == str(card_info.chat.id)].index][0]}\n"
        f"<b>СУММА:</b> {abs(float(card_info.text.split()[1]))}\n"
        f"<b>ТВОЙ СЧЕТ</b>: {prs['БАНК СЧЕТ'].values[prs['БАНК КАРТА'][prs['БАНК КАРТА'] == str(card_info.text.split()[0])].index[0]]}",
        parse_mode='html')


@tifa.message_handler(commands=['letter'])
def letter(message):
    if prs['СТАТУС'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index[0]] == 'АДМИН':
        sent = tifa.send_message(message.chat.id,
                                 'Напиши письмо в формате (для рассылки идентификатор - ВСЕ) ИДЕНТИФИКАТОР ОРГАН.ТЕКСТ',
                                 parse_mode='html')
        tifa.register_next_step_handler(sent, send_go)

    else:
        sent = tifa.send_message(message.chat.id, 'Напиши обращение', parse_mode='html')
        tifa.register_next_step_handler(sent, get_id)


def send_go(attention):
    if str(attention.text.upper().split()[0]) == 'ВСЕ':
        for i in prs['ЦНАП'].tolist():
            if i != '-':
                tifa.send_message(int(i),
                                  f"<b><u>УВЕДОМЛЕНИЕ</u></b>\n"
                                  f"<b>ОТПРАВИТЕЛЬ:</b> {''.join(attention.text.split('.')[0].split()[1:])}\n"
                                  f"<b>ТЕКСТ:</b>\n{'. '.join(attention.text.split('.')[1:])}", parse_mode='html')
    else:
        tifa.send_message(int(prs['ЦНАП'].values[prs['ИДЕНТИФИКАТОР'][prs['ИДЕНТИФИКАТОР'] == str(attention.text.split()[0])].index[0]]),
                          f"<b><u>УВЕДОМЛЕНИЕ</u></b>\n"
                          f"<b>ОТПРАВИТЕЛЬ:</b> {''.join(attention.text.split('.')[0].split()[1:])}\n"
                          f"<b>ТЕКСТ:</b>\n{'. '.join(attention.text.split('.')[1:])}", parse_mode='html')
        tifa.send_message(int(prs['ЦНАП'].values[prs['СТАТУС'][prs['СТАТУС'] == 'АДМИН'].index[0]]),
                          f"<b><u>УСПЕШНО ОТПРАВЛЕНО</u></b>\n"
                          f"<b>ПОЛУЧАТЕЛЬ:</b> {prs['ФАМИЛИЯ'].values[prs['ИДЕНТИФИКАТОР'][prs['ИДЕНТИФИКАТОР'] == str(attention.text.split()[0])].index[0]]} {prs['ИМЯ'].values[prs['ИДЕНТИФИКАТОР'][prs['ИДЕНТИФИКАТОР'] == str(attention.text.split()[0])].index[0]]} {prs['ОТЧЕСТВО'].values[prs['ИДЕНТИФИКАТОР'][prs['ИДЕНТИФИКАТОР'] == str(attention.text.split()[0])].index[0]]}\n"
                          f"<b>ОТПРАВИТЕЛЬ:</b> {''.join(attention.text.split('.')[0].split()[1:])}\n"
                          f"<b>ТЕКСТ:</b>\n{'. '.join(attention.text.split('.')[1:])}", parse_mode='html')


def get_id(itext):
    tifa.send_message(int(prs['ЦНАП'].values[prs['СТАТУС'][prs['СТАТУС'] == 'АДМИН'].index[0]]),
                      f"<b><u>УВЕДОМЛЕНИЕ</u></b>\n"
                      f"<b>ИДЕНТИФИКАТОР:</b> {prs['ИДЕНТИФИКАТОР'].values[prs['ЦНАП'][prs['ЦНАП'] == str(itext.chat.id)].index][0]}\n"
                      f"<b>ОТПРАВИТЕЛЬ:</b> {prs['ФАМИЛИЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(itext.chat.id)].index][0]} {prs['ИМЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(itext.chat.id)].index][0]} {prs['ОТЧЕСТВО'].values[prs['ЦНАП'][prs['ЦНАП'] == str(itext.chat.id)].index][0]}\n"
                      f"<b>ТЕКСТ:</b>\n{itext.text}", parse_mode='html')
    tifa.send_message(itext.chat.id, f"<b><u>УСПЕШНО ОТПРАВЛЕНО</u></b>\n"
                                     f"<b>ИДЕНТИФИКАТОР:</b> {prs['ИДЕНТИФИКАТОР'].values[prs['ЦНАП'][prs['ЦНАП'] == str(itext.chat.id)].index][0]}\n"
                                     f"<b>ОТПРАВИТЕЛЬ:</b> {prs['ФАМИЛИЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(itext.chat.id)].index][0]} {prs['ИМЯ'].values[prs['ЦНАП'][prs['ЦНАП'] == str(itext.chat.id)].index][0]} {prs['ОТЧЕСТВО'].values[prs['ЦНАП'][prs['ЦНАП'] == str(itext.chat.id)].index][0]}\n"
                                     f"<b>ТЕКСТ:</b>\n{itext.text}", parse_mode='html')

@tifa.message_handler(commands=['base'])
def base(message):
    if prs['СТАТУС'].values[prs['ЦНАП'][prs['ЦНАП'] == str(message.chat.id)].index[0]] == 'АДМИН':
        tifa.send_document(message.chat.id, open('personality.csv', 'rb'))
        int("Error")
    else:
        tifa.send_message(message.chat.id, 'У вас нет доступа к этой информации. Уровень доступа: АДМИН',
                          parse_mode='html')


while True:
    try:
        tifa.polling(none_stop=True)
    except:
        time.sleep(0.1)
        prs = pd.read_csv('personality.csv')