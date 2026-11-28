from aiogram import Router
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Bot
import asyncio

router = Router()

subscribers = set()

async def notifier(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, 'Ваше стандартное сообщение')
                except:
                    pass

        await asyncio.sleep(10)

@router.message(Command('start'))
async def start(message: Message):
    await message.answer(
        f'Привет, {message.from_user.first_name}!\n'
        'Я могу помочь с рассылкой!\n\n'
        '<b>Команды</b>:\n\n'
        '<b>/subscribe</b> — <i>подписка на уведомления</i>\n'
        '<b>/unsubscribe</b> — <i>отписка от уведомлений</i>\n'
        '<b>/subscribers</b> — <i>список подписчиков</i>',
        parse_mode=ParseMode.HTML
    )

@router.message(Command('subscribe'))
async def subscribe(message: Message):
    user_id = message.from_user.id

    subscribers.add(user_id)

    await message.answer('Вы подписались!')


@router.message(Command('unsubscribe'))
async def unsubscribe(message: Message):
    user_id = message.from_user.id

    subscribers.discard(user_id)

    await message.answer('Вы отписались!')


@router.message(Command('subscribers'))
async def subscribers_list(message: Message):
    if not subscribers:
        await message.answer('Подписчиков пока нет!')
        return

    text = 'Подписчики:\n'
    for uid in subscribers:
        text += f'{uid}\n'

    await message.answer(text)
