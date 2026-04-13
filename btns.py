from aiogram.types import ReplyKeyboardMarkup,KeyboardButton



menu_btn = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="/start"),KeyboardButton(text="/help")]
    ],resize_keyboard=True
)




helpbtn = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="/contackt",request_contact=True)],
        [KeyboardButton(text="/lokation",request_location=True)]
    ],resize_keyboard=True
)