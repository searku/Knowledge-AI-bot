# Knowledge AI Bot

## Description

**Knowledge AI Bot** — это Telegram-бот ассистент на базе искусственного интеллекта.

Бот создан для помощи пользователям в решении задач, обучении и общении. 
Он способен адаптироваться под разные сценарии: от структурированного изучения новых тем до свободного диалога.

## Features

- Умный диалог с пользователем
- Ответы на вопросы с использованием AI
- Помощь в обучении и изучении новых тем
- Объяснение сложных понятий простым языком
- Решение задач и помощь с идеями
- Поддержка продуктивного общения

## Technologies

Проект разработан с использованием:

- Python
- Telegram Bot API
- Aiogram 3.x
- AI API
- Async programming

## Project Structure

```
Knowledge-AI-Bot/
│
├── bot/
│   ├── main.py
│   ├── handlers/
│   └── ...
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone repository:

```bash
git clone https://github.com/USERNAME/Knowledge-AI-Bot.git
```

Go to project folder:

```bash
cd Knowledge-AI-Bot
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create `.env` file:

```
BOT_TOKEN=your_token
AI_API_KEY=your_key
```

Add your API keys.

## Running

Start the bot:

```bash
python main.py
```

After launching, the bot will be available in Telegram.