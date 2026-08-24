import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

from db_normativ_24 import save_info

token = "8246606150:AAGE6qCGc993q3E3xCczshkdK8kSAe60Eb8"
bot = Bot(token)
dp = Dispatcher()

info = {}


@dp.message()
async def general(message: types.Message):
    user_id = message.from_user.id

    if message.text == '/start':
        await starter(message)
    elif user_id in info:
        if 'phone' not in info[user_id]:
            await ask_phone(message)
        elif 'address' not in info[user_id]:
            await ask_address(message)
        else:
            await total(message)


async def starter(message: types.Message):
    user_id = message.from_user.id
    info[user_id] = {}

    if message.from_user.username is not None:
        user_name = message.from_user.username
    else:
        user_name = "User name mavud emas"

    fullname = message.from_user.full_name
    info[user_id]['user_name'] = user_name
    info[user_id]['fullname'] = fullname

    button = [
        [types.KeyboardButton(text='Share contact', request_contact=True)]
    ]
    keyboard = types.ReplyKeyboardMarkup(keyboard=button, resize_keyboard=True)
    await message.answer("Telefon raqamingizni yuboring?", reply_markup=keyboard)


async def ask_phone(message: types.Message):
    user_id = message.from_user.id
    if message.contact:
        phone = message.contact.phone_number
    else:
        phone = message.text
    info[user_id]['phone'] = phone
    remove_keyboard = types.ReplyKeyboardRemove()
    await message.answer('Manzilingizni yozing:', reply_markup=remove_keyboard)


async def ask_address(message: types.Message):
    user_id = message.from_user.id
    address = message.text
    info[user_id]['address'] = address
    await total(message)


async def total(message: types.Message):
    user_id = message.from_user.id
    user_name = info[user_id]['user_name']
    fullname = info[user_id]['fullname']
    phone = info[user_id]['phone']
    address = info[user_id]['address']
    save_info(user_id, user_name, fullname, phone, address)

    text = f"User name: {user_name}\nFullname: {fullname}\nPhone number: {phone}\nAddress: {address}"

    await message.answer(f"Sizning ma'lumotlaringiz:\n{text}")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())