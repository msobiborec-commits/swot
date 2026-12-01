import os
import asyncio
import threading
import discord
from discord.ext import tasks
from flask import Flask

# --- ВЕБ-СЕРВЕР ДЛЯ RENDER ---
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

threading.Thread(target=run_web, daemon=True).start()
# -----------------------------

intents = discord.Intents.default()
intents.members = True
intents.message_content = True  # Требуется для чтения содержимого/событий сообщений

bot = discord.Client(intents=intents)

# Список ID и принудительных ников
TARGET_USERS = {
    1516201985916010549: "FUT LOVER",
    1455691169337180290: "MISTER FISTING",
    1544448201908559984: "VODALAZ",
    1078417247179116635: "PANTERA",
    953730056293871667: "BOB OF ANUS",
    1544794673107697765: "Qcold_1-4klas",
    1002934535106854913: "VODOLAZ KUKICH",
    1388207892435439928: "(ua) q_col_dick in my ass",
    1548404368003440643: "UA AI #ГЕЙ",
    1495214128019538010: "FEMBOY LOVERS",
    1491765680092086336: "ОЧКАСТЫЙ КУКОЛД",
    1108106597038825482: "Limon4ik",
    1540714638583533678: "Men o‘z onamni sikdim",
    956706634711834666: "Mr. Pidor",
    1149818909051064432: "ВЗЛОМ ОЧКА",
    1537876075315728445: "SunShluhi 6:00",
    1059468556858834956: "SpongeBOB-впитиваю как губка",
    1330714599875547136: "Батя СВИНОферма",
    1006907961274286181: "МАТЬ на ШАМПУРЕ",
    929366831951671316: "FUTболирую свою мать",
    672973178171031622: "КУРКА ТАП-ТАП"
}

# Задача выполняется каждые 10 секунд
@tasks.loop(seconds=15)
async def check_nicknames():
    for guild in bot.guilds:
        for user_id, forced_nickname in TARGET_USERS.items():
            member = guild.get_member(user_id)
            if member:
                # Если никнейм не совпадает с нужным
                if member.display_name != forced_nickname:
                    try:
                        await member.edit(nick=forced_nickname)
                        print(f"[Успешно] Ник {member.name} сброшен на '{forced_nickname}'!")
                        # Небольшая пауза между запросами, чтобы Discord не банил IP
                        await asyncio.sleep(2)
                    except discord.Forbidden:
                        print(f"[ОШИБКА] Нет прав изменить ник {member.name}! Подними роль бота выше.")
                    except Exception as e:
                        print(f"[ОШИБКА при смене ника {member.name}]: {e}")

@check_nicknames.before_loop
async def before_check():
    # Ждем полного запуска бота перед стартом цикла
    await bot.wait_until_ready()

@bot.event
async def on_ready():
    print(f"--- Бот {bot.user} успешно запущен и отслеживает ники! ---")
    if not check_nicknames.is_running():
        check_nicknames.start()

# --- АВТОУДАЛЕНИЕ СООБЩЕНИЙ ПО USER ID ---
TARGET_DELETE_USER_ID = 0 # <--- ВСТАВЬ ID ИГРОКА СЮДА

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.author.id == TARGET_DELETE_USER_ID:
        try:
            await message.delete()
            print(f"[Удалено] Сообщение от {message.author} успешно удалено.")
        except discord.Forbidden:
            print(f"[ОШИБКА] Нет прав на удаление сообщения {message.author}! Проверь роль бота.")
        except Exception as e:
            print(f"[ОШИБКА при удалении сообщения]: {e}")

TOKEN = os.environ.get("DISCORD_TOKEN")
if TOKEN:
    bot.run(TOKEN)
