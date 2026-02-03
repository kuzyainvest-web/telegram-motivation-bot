import telebot
import os
import random
import json
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

MOTIVATION_QUOTES = [
    "✨ Не ждите идеального момента, возьмите момент и сделайте его идеальным.",
    "🚀 Мечты не работают, пока не работаешь ты.",
]

# 📁 ФАЙЛ ДЛЯ СОХРАНЕНИЯ (ИЗМЕНЕНО ДЛЯ RAILWAY)
TASKS_FILE = os.path.join(os.path.dirname(__file__), "user_tasks.json")

def load_tasks():
    try:
        if os.path.exists(TASKS_FILE):
            with open(TASKS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except:
        pass
    return {}

def save_tasks(tasks_data):
    try:
        with open(TASKS_FILE, 'w', encoding='utf-8') as f:
            json.dump(tasks_data, f, ensure_ascii=False, indent=2)
    except:
        pass

user_tasks = load_tasks()
print(f"📂 Загружено задач для {len(user_tasks)} пользователей")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = str(message.from_user.id)
    
    if user_id not in user_tasks:
        user_tasks[user_id] = []
        save_tasks(user_tasks)
    
    task_count = len(user_tasks[user_id])
    bot.reply_to(message, f"👋 Привет! Задач: {task_count} (Бот в облаке ☁️)")

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, "✅ /addtask - добавить\n✅ /tasks - показать\n✅ /done - выполнить\n✅ /del - удалить\n☁️ *Бот работает в облаке!*")

@bot.message_handler(commands=['tasks'])
def show_tasks(message):
    user_id = str(message.from_user.id)
    
    if user_id not in user_tasks or len(user_tasks[user_id]) == 0:
        bot.reply_to(message, "📝 Нет задач")
        return
    
    tasks_text = "Ваши задачи:\n"
    for i, task in enumerate(user_tasks[user_id], 1):
        tasks_text += f"{i}. {task}\n"
    
    bot.reply_to(message, tasks_text)

@bot.message_handler(commands=['addtask'])
def add_task(message):
    user_id = str(message.from_user.id)
    task_text = message.text.replace('/addtask', '').strip()
    
    if not task_text:
        bot.reply_to(message, "Напиши: /addtask Купить молоко")
        return
    
    if user_id not in user_tasks:
        user_tasks[user_id] = []
    
    user_tasks[user_id].append(task_text)
    save_tasks(user_tasks)
    
    bot.reply_to(message, f"✅ Добавлено: {task_text}")

@bot.message_handler(commands=['done'])
def done_task(message):
    user_id = str(message.from_user.id)
    
    if user_id not in user_tasks or len(user_tasks[user_id]) == 0:
        bot.reply_to(message, "📝 Нет задач")
        return
    
    try:
        task_num = int(message.text.replace('/done', '').strip())
        
        if task_num < 1 or task_num > len(user_tasks[user_id]):
            bot.reply_to(message, f"Укажи номер от 1 до {len(user_tasks[user_id])}")
            return
        
        task_index = task_num - 1
        task_text = user_tasks[user_id][task_index]
        
        del user_tasks[user_id][task_index]
        save_tasks(user_tasks)
        
        bot.reply_to(message, f"🎉 Выполнено: {task_text}")
        
    except:
        bot.reply_to(message, "Напиши: /done 1")

@bot.message_handler(commands=['del'])
def delete_task(message):
    user_id = str(message.from_user.id)
    
    if user_id not in user_tasks or len(user_tasks[user_id]) == 0:
        bot.reply_to(message, "📝 Нет задач")
        return
    
    try:
        task_num = int(message.text.replace('/del', '').strip())
        
        if task_num < 1 or task_num > len(user_tasks[user_id]):
            bot.reply_to(message, f"Укажи номер от 1 до {len(user_tasks[user_id])}")
            return
        
        task_index = task_num - 1
        task_text = user_tasks[user_id][task_index]
        
        del user_tasks[user_id][task_index]
        save_tasks(user_tasks)
        
        bot.reply_to(message, f"🗑️ Удалено: {task_text}")
        
    except:
        bot.reply_to(message, "Напиши: /del 1")

@bot.message_handler(commands=['quote'])
def send_quote(message):
    quote = random.choice(MOTIVATION_QUOTES)
    bot.reply_to(message, f"💫 Цитата:\n{quote}")

if __name__ == "__main__":
    print("=" * 50)
    print("☁️  БОТ ЗАПУЩЕН В ОБЛАКЕ (RAILWAY)")
    print("=" * 50)
    print(f"📁 Файл задач: {TASKS_FILE}")
    print(f"👥 Пользователей: {len(user_tasks)}")
    print("✅ /addtask - добавить")
    print("✅ /tasks - показать")
    print("✅ /done - выполнить")
    print("✅ /del - удалить")
    print("=" * 50)
    bot.polling(none_stop=True)
