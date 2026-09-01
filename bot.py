import os
import threading
import discord
from flask import Flask

# --- ВЕБ-СЕРВЕР ДЛЯ ПРОХОЖДЕНИЯ HEALTH CHECK НА RENDER ---
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_web():
    # Render передает порт через переменную окружения PORT
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# Запускаем Flask в отдельном потоке
threading.Thread(target=run_web, daemon=True).start()
# ------------------------------------------------

intents = discord.Intents.default()
intents.members = True

bot = discord.Client(intents=intents)

# Твой список ID и принудительных ников
TARGET_USERS = {
    1516201985916010549: "FUT LOVER",
    1455691169337180290: "MISTER FISTING",
    1544448201908559984: "VODALAZ",
    1078417247179116635: "PANTERA",
    953730056293871667: "π2-SHOCK"
}

@bot.event
async def on_ready():
    print(f"--- Бот {bot.user} успешно запущен и работает 24/7! ---")

@bot.event
async def on_member_update(before, after):
    if after.id in TARGET_USERS:
        forced_nickname = TARGET_USERS[after.id]
        if after.display_name != forced_nickname:
            try:
                await after.edit(nick=forced_nickname)
                print(f"[Успешно] Ник {after.name} изменен на '{forced_nickname}'!")
            except discord.Forbidden:
                print(f"[ОШИБКА] Нет прав изменить ник {after.name}! Подними роль бота выше роли этого юзера.")
            except Exception as e:
                print(f"[ОШИБКА]: {e}")

# ВСТАВЬ СЮДА НОВЫЙ СБРОШЕННЫЙ ТОКЕН
bot.run("MTU0NDQ0ODEzOTM4ODUyMjU4Nw.G-b5fx.HEupHzHXS8uiIl-5uDe96tfYap-r-aW2IOA1g0")
