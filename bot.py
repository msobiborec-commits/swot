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
intents.message_content = True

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
    672973178171031622: "КУРКА ТАП-ТАП",
    1041422271249653850: "УПИТАНЫЙ КУКОЛД",
    1078316190058954902: "ПОДСАСИВАЕТ ЗА КУКОЛДАМЫ",
    1030486039313264650: "ФУТБОЛИСТ",
    840619161129844767: "SVOuMat1eBALL",
    1105085072400470027: "RETRO HUI"
}

# Настройки для пинга BOB OF ANUS
BOB_USER_ID = 0
TARGET_CHANNEL_ID = 1544398769603481692  # ID текстового канала

# Задача выполняется каждые 15 секунд
@tasks.loop(seconds=15)
async def check_nicknames():
    for guild in bot.guilds:
        for user_id, forced_nickname in TARGET_USERS.items():
            member = guild.get_member(user_id)
            if member and member.display_name != forced_nickname:
                try:
                    await member.edit(nick=forced_nickname)
                    print(f"[Успешно] Ник {member.name} сброшен на '{forced_nickname}'!")
                    await asyncio.sleep(2)
                except discord.Forbidden:
                    print(f"[ОШИБКА] Нет прав изменить ник {member.name}! Подними роль бота выше.")
                except Exception as e:
                    print(f"[ОШИБКА при смене ника {member.name}]: {e}")

@check_nicknames.before_loop
async def before_check():
    await bot.wait_until_ready()

# Задача выполняется каждую минуту: пингует BOB OF ANUS, пока он не в войсе
@tasks.loop(seconds=15)
async def ping_bob():
    channel = bot.get_channel(TARGET_CHANNEL_ID)
    if channel is None:
        try:
            channel = await bot.fetch_channel(TARGET_CHANNEL_ID)
        except Exception as e:
            print(f"[ОШИБКА] Не удалось получить канал {TARGET_CHANNEL_ID}: {e}")
            return

    guild = channel.guild
    member = guild.get_member(BOB_USER_ID)
    if member is None:
        try:
            member = await guild.fetch_member(BOB_USER_ID)
        except Exception as e:
            print(f"[ОШИБКА] Участник {BOB_USER_ID} не найден на сервере '{guild.name}': {e}")
            return

    if member.voice is None:
        try:
            await channel.send(
                f"{member.mention} ты куколд",
                allowed_mentions=discord.AllowedMentions(users=True)
            )
            print(f"[Пинг] Отправлено сообщение для {member.name} в #{channel.name}")
        except discord.Forbidden:
            print(f"[ОШИБКА] Нет прав писать в канал #{channel.name}!")
        except Exception as e:
            print(f"[ОШИБКА при отправке пинга]: {e}")
    else:
        print(f"[Пропуск] {member.name} сейчас в войсе ({member.voice.channel.name}), пинг не отправлен.")

@ping_bob.before_loop
async def before_ping_bob():
    await bot.wait_until_ready()

@bot.event
async def on_ready():
    print(f"--- Бот {bot.user} успешно запущен и отслеживает ники! ---")
    if not check_nicknames.is_running():
        check_nicknames.start()
    if not ping_bob.is_running():
        ping_bob.start()

# --- АВТОУДАЛЕНИЕ СООБЩЕНИЙ ПО USER ID ---
TARGET_DELETE_USER_ID = 0  # <--- ВСТАВЬ ID ИГРОКА СЮДА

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
