from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
from config import cfg


class SubCheck(BaseMiddleware):
    async def __call__(self, handler, event, data):
        uid = None
        if isinstance(event, Message):
            uid = event.from_user.id
        elif isinstance(event, CallbackQuery):
            uid = event.from_user.id

        if uid and uid not in cfg.owner_list:
            bot = data.get('bot')
            if bot:
                try:
                    member = await bot.get_chat_member(cfg.CHANNEL_ID, uid)
                    if member.status in ('left', 'kicked', 'banned'):
                        from keyboards import kb_podpiska
                        text = "❌ Для использования бота необходимо подписаться на канал"
                        if isinstance(event, Message):
                            await event.answer(text, reply_markup=kb_podpiska(cfg.CHANNEL_LINK))
                        elif isinstance(event, CallbackQuery):
                            await event.message.answer(text, reply_markup=kb_podpiska(cfg.CHANNEL_LINK))
                            await event.answer()
                        return
                except Exception:
                    pass
        return await handler(event, data)


class UsernameCheck(BaseMiddleware):
    async def __call__(self, handler, event, data):
        user = None
        if isinstance(event, Message):
            user = event.from_user
        elif isinstance(event, CallbackQuery):
            user = event.from_user

        if user:
            if not user.username:
                text = "⚠️ <b>Для работы с ботом вам необходимо установить имя пользователя (username) в настройках вашего профиля Telegram!</b>\n\nПосле установки юзернейма введите /start."
                if isinstance(event, Message):
                    await event.answer(text, parse_mode="HTML")
                elif isinstance(event, CallbackQuery):
                    await event.message.answer(text, parse_mode="HTML")
                    await event.answer()
                return
        return await handler(event, data)

