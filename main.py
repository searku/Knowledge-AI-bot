import telebot
from google import genai
from google.genai import types
from config import TOKEN
from config import GEMINI_API_KEY

bot = telebot.TeleBot(TOKEN)

client = genai.Client(
    api_key=GEMINI_API_KEY
)


users = {}


def ask_ai(text):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=text,
        config=types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(
                thinking_level="HIGH"
            )
        )
    )

    return response.text



@bot.message_handler(commands=['start'])
def start(message):

    users[message.chat.id] = "start"

    bot.send_message(
        message.chat.id,
        """
Привет! Я ИИ помощник.

Команды:

/help - помощь
/learn - обучение
/solve - решить задачу
/chat - свободный разговор
"""
    )



@bot.message_handler(commands=['help'])
def help_cmd(message):

    bot.send_message(
        message.chat.id,
        """
Доступные команды:

/learn
Я объясню тему и дам материал.

/solve
Помогу решить задачу по шагам.

/chat
Обычный разговор с ИИ.
"""
    )



@bot.message_handler(commands=['learn'])
def learn(message):

    users[message.chat.id] = "learning"

    bot.send_message(
        message.chat.id,
        "Какую тему хочешь изучить?"
    )



@bot.message_handler(commands=['solve'])
def solve(message):

    users[message.chat.id] = "solving"

    bot.send_message(
        message.chat.id,
        """
Отправь задачу.

Сначала я:
1) объясню теорию
2) покажу способ решения
3) дам готовый ответ
"""
    )



@bot.message_handler(commands=['chat'])
def chat(message):

    users[message.chat.id] = "chat"

    bot.send_message(
        message.chat.id,
        "Пиши, что хочешь обсудить."
    )



@bot.message_handler(content_types=['text'])
def messages(message):

    user_id = message.chat.id
    text = message.text


    if user_id not in users:
        bot.send_message(
            user_id,
            "Напиши /start"
        )
        return


    mode = users[user_id]


    if mode == "learning":

        prompt = f"""
Ты учитель.

Сначала объясни тему простыми словами.
Дай примеры.
Потом предложи небольшое упражнение.

Тема:
{text}
"""


    elif mode == "solving":

        prompt = f"""
Ты помощник по учебе.

Не давай сразу ответ.

Сначала:
1. объясни правило
2. покажи шаги
3. дай финальное решение

Задача:
{text}
"""


    else:

        prompt = text



    answer = ask_ai(prompt)


    bot.send_message(
        user_id,
        answer
    )



bot.infinity_polling()