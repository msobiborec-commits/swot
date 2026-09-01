import os
import asyncio
import threading
import discord
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

threading.Thread(target=run_web, daemon=True).start()

intents = discord.Intents.default()
intents.members = True

bot = discord.Client(intents=intents)

TARGET_USERS = {
    1516201985916010549: "FUT LOVER",
    1455691169337180290: "MISTER FISTING",
    1544448201908559984: "VODALAZ",
    1078417247179116635: "PANTERA",
    953730056293871667: "π2-SHOCK"
}

# Множество для защиты от спама запросами
updating_users = set()

@bot.event
async def on_ready():
    print(f"--- Бот {bot.user} успешно запущен! ---")

@bot.event
async def on_member_update(before, after):
    if after.id in TARGET_USERS:
        forced_nickname = TARGET_USERS[after.id]
        
        # Проверяем никнейм и то, что пользователь прямо сейчас не обновляется
        if after.display_name != forced_nickname and after.id not in updating_users:
            updating_users.add(after.id)
            try:
                await after.edit(nick=forced_nickname)
                print(f"[Успешно] Ник {after.name} изменен на '{forced_nickname}'!")
                # Задержка 5 секунд, чтобы избежать Rate Limit от Discord/Cloudflare
                await asyncio.sleep(5)
            except discord.Forbidden:
                print(f"[ОШИБКА] Нет прав изменить ник {after.name}! Подними роль бота выше.")
            except Exception as e:
                print(f"[ОШИБКА]: {e}")
            finally:
                updating_users.remove(after.id)

TOKEN = os.environ.get("DISCORD_TOKEN")
if TOKEN:
    bot.run(TOKEN)
