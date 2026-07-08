from aiogram.types import (
    InlineKeyboardMarkup, InlineKeyboardButton,
    ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
)
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from emojis import e, E_BEELINE, E_PROFILE, E_PHONE, E_BACK, E_SETTINGS, E_BOLT, E_LIKE, E_ARROW, E_MSG, E_ROBOT, E_PHPLUS, E_GIFT, E_DOLLAR, E_EYE, E_STAR, E_INPUT


def kb_podpiska(channel_link):
    b = InlineKeyboardBuilder()
    b.button(text="📢 Подписаться на канал", url=channel_link)
    b.button(text=f"{e(E_LIKE,'✅')} Проверить подписку", callback_data="check_sub")
    b.adjust(1)
    return b.as_markup()


def kb_glavnoe_menu():
    b = ReplyKeyboardBuilder()
    b.button(text=f"{e(E_BEELINE,'🐝')} Билайн")
    b.button(text=f"{e(E_PROFILE,'👤')} Профиль")
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)


def kb_bilain_menu():
    b = InlineKeyboardBuilder()
    b.button(text=f"{e(E_PHONE,'📞')} Сдать с холдом", callback_data="tip:hold")
    b.button(text=f"{e(E_PHPLUS,'📲')} Сдать без холда", callback_data="tip:no_hold")
    b.button(text=f"{e(E_EYE,'👁')} Мои номера", callback_data="moi_nomera")
    b.button(text=f"{e(E_BACK,'◀️')} Назад", callback_data="nazad_main")
    b.adjust(1)
    return b.as_markup()


def kb_profil(uid):
    b = InlineKeyboardBuilder()
    b.button(text=f"{e(E_DOLLAR,'💲')} Вывод средств", callback_data="vivod")
    b.button(text=f"{e(E_ARROW,'🔁')} Реферальная система", callback_data="referal")
    b.button(text=f"{e(E_BACK,'◀️')} Назад", callback_data="nazad_main")
    b.adjust(1)
    return b.as_markup()


def kb_referal():
    b = InlineKeyboardBuilder()
    b.button(text=f"{e(E_GIFT,'🎁')} Поделиться ссылкой", callback_data="share_ref")
    b.button(text=f"{e(E_BACK,'◀️')} Назад", callback_data="profil")
    b.adjust(1)
    return b.as_markup()


def kb_otmena_vvoda():
    b = InlineKeyboardBuilder()
    b.button(text="🔴 Отмена", callback_data="otmena_vvoda")
    b.adjust(1)
    return b.as_markup()


def kb_operator_vzyal(zid):
    b = InlineKeyboardBuilder()
    b.button(text="⚡ Взять в работу", callback_data=f"vzyal:{zid}")
    b.adjust(1)
    return b.as_markup()


def kb_operator_rabota(zid):
    b = InlineKeyboardBuilder()
    b.button(text=f"{e(E_INPUT,'✉️')} Запросить код", callback_data=f"zapros_kod:{zid}")
    b.button(text=f"🔴 Отменить заявку", callback_data=f"otmenit:{zid}")
    b.button(text=f"{e(E_LIKE,'✅')} Завершить", callback_data=f"zavershit:{zid}")
    b.adjust(1)
    return b.as_markup()


def kb_sdatchik_kod(zid):
    b = InlineKeyboardBuilder()
    b.button(text=f"{e(E_INPUT,'📝')} Ввести код", callback_data=f"vvesti_kod:{zid}")
    b.button(text=f"{e(E_BOLT,'⚡')} Запросить повторно", callback_data=f"povtor_sms:{zid}")
    b.adjust(1)
    return b.as_markup()


def kb_admin():
    b = InlineKeyboardBuilder()
    b.button(text=f"{e(E_STAR,'📊')} Статистика", callback_data="admin_stat")
    b.button(text=f"{e(E_MSG,'📣')} Рассылка", callback_data="admin_rassylka")
    b.button(text=f"{e(E_ROBOT,'🤖')} Управление операторами", callback_data="admin_opers")
    b.button(text="⚙️ Бонус реферала", callback_data="admin_set:ref")
    b.button(text="⚙️ Выплата за номер", callback_data="admin_set:submit")
    b.adjust(1)
    return b.as_markup()



def kb_operator_menu():
    b = ReplyKeyboardBuilder()
    b.button(text=f"{e(E_PHONE,'📞')} Очередь номеров")
    b.button(text=f"{e(E_SETTINGS,'⚙️')} Панель")
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)


def kb_remove():
    return ReplyKeyboardRemove()


def kb_vyplata_vzyal(pid):
    b = InlineKeyboardBuilder()
    b.button(text="⚡ Взять в работу", callback_data=f"payout_vzyal:{pid}")
    return b.as_markup()


def kb_vyplata_rabota(pid):
    b = InlineKeyboardBuilder()
    b.button(text="✅ Выплатил", callback_data=f"payout_pay:{pid}")
    b.button(text="◀️ Назад", callback_data=f"payout_back:{pid}")
    b.adjust(1)
    return b.as_markup()


def kb_vivod_podtverdit():
    b = InlineKeyboardBuilder()
    b.button(text="✅ Да, отправить заявку", callback_data="vivod_confirm")
    b.button(text="🔴 Отмена", callback_data="vivod_cancel")
    b.adjust(1)
    return b.as_markup()

