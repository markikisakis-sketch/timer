import time
import telebot
from telebot import types

API_TOKEN = '8702383178:AAH2SsrAVFw8mzTj1TeYvWnpbretxqb7k6w'
ALLOWED_USER_ID = 1773170385

bot = telebot.TeleBot(API_TOKEN)

@bot.inline_handler(lambda query: True)
def query_text(inline_query):
    if inline_query.from_user.id != ALLOWED_USER_ID:
        return
    try:
        text = inline_query.query.strip()
        seconds = int(text) if text.isdigit() else 10
        if seconds <= 0: seconds = 10
    except Exception:
        seconds = 10

    r = types.InlineQueryResultArticle(
        id='1',
        title=f'⏳ Запустить таймер на {seconds} сек.',
        description='Нажмите, чтобы отправить бесшумный таймер',
        input_message_content=types.InputTextMessageContent(
            message_text=f'⏳ Таймер запущен: **{seconds}** сек.'
        )
    )
    bot.answer_inline_query(inline_query.id, [r], cache_time=1)

@bot.chosen_inline_result_handler(lambda chosen_inline_result: True)
def chosen_inline_result_action(chosen_inline_result):
    text = chosen_inline_result.query.strip()
    seconds = int(text) if text.isdigit() else 10
    inline_message_id = chosen_inline_result.inline_message_id
    
    while seconds > 0:
        time.sleep(1)
        seconds -= 1
        try:
            if seconds == 0:
                bot.edit_message_text(
                    text='🔄 Время вышло! Таймер обнулен.',
                    inline_message_id=inline_message_id
                )
            else:
                bot.edit_message_text(
                    text=f'⏳ Осталось: **{seconds}** сек.',
                    inline_message_id=inline_message_id
                )
        except Exception:
            break

if __name__ == '__main__':
    bot.infinity_polling()
  
