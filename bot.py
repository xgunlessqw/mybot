from aiogram import Bot, Dispatcher, executor, types

API_TOKEN = "8435845045:AAFFyxi87rEhJINaM1JsqNmb5MvGb_Gr4T4"
ADMIN_CHAT_ID = -1003181028685  # id группы или твой id

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

user_data = {}

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    user_data[message.from_user.id] = {}
    await message.answer("Привет! Введи логин:")

@dp.message_handler(lambda m: not user_data[m.from_user.id].get("login"))
async def get_login(message: types.Message):
    user_data[message.from_user.id]["login"] = message.text
    await message.answer("Теперь введи сервер и IP:")

@dp.message_handler(lambda m: not user_data[m.from_user.id].get("server"))
async def get_server(message: types.Message):
    user_data[message.from_user.id]["server"] = message.text
    await message.answer("Укажи цену доната:")

@dp.message_handler(lambda m: not user_data[m.from_user.id].get("price"))
async def get_price(message: types.Message):
    user_data[message.from_user.id]["price"] = message.text
    await message.answer("Напиши название доната:")

@dp.message_handler(lambda m: not user_data[m.from_user.id].get("donate"))
async def get_donate(message: types.Message):
    user_data[message.from_user.id]["donate"] = message.text

    data = user_data[message.from_user.id]
    text = (
        f"📩 Новый запрос:\n"
        f"👤 Логин: {data['login']}\n"
        f"🌍 Сервер: {data['server']}\n"
        f"💰 Цена: {data['price']}\n"
        f"🎁 Донат: {data['donate']}"
    )

    # Отправка в группу или админу
    await bot.send_message(ADMIN_CHAT_ID, text)
    await message.answer("✅ Данные отправлены администратору!")
    user_data[message.from_user.id] = {}  # очищаем
