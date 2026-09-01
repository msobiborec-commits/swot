import discord

# Включаем необходимые интенты для слежки за участниками
intents = discord.Intents.default()
intents.members = True

bot = discord.Client(intents=intents)

# =============================================================
# СПИСОК ПОЛЬЗОВАТЕЛЕЙ И ИХ НИКНЕЙМОВ
# Добавляйте сюда ID участников (без кавычек) и нужный ник через двоеточие.
# В конце каждой строки (кроме последней) ставьте запятую!
# =============================================================
TARGET_USERS = {
    1516201985916010549: "FUT LOVER",
    1455691169337180290: "MISTER FISTING",
    1544448201908559984: "VODALAZ",
    1078417247179116635: "PANTERA",
    953730056293871667: "π2-SHOCK"
}
# =============================================================

@bot.event
async def on_ready():
    print(f"--- Бот {bot.user} успешно запущен! ---")
    print(f"Слежу за пользователями в количестве: {len(TARGET_USERS)} чел.")

@bot.event
async def on_member_update(before, after):
    # Проверяем, есть ли ID пользователя в нашем списке
    if after.id in TARGET_USERS:
        # Получаем никнейм, который ДОЛЖЕН быть у этого пользователя
        forced_nickname = TARGET_USERS[after.id]
        
        # Если его текущий ник не совпадает с заданным
        if after.display_name != forced_nickname:
            try:
                await after.edit(nick=forced_nickname)
                print(f"[Успешно] Ник пользователя {after.name} (ID: {after.id}) изменен обратно на '{forced_nickname}'!")
            except discord.Forbidden:
                print(f"[ОШИБКА] У бота нет прав изменить ник пользователю {after.name}!")
                print("Причины:")
                print("1. Роль бота СНИЖУ роли этого пользователя в Настройках сервера -> Роли.")
                print("2. Этот пользователь является Владельцем сервера (корона в списке участников).")
            except Exception as e:
                print(f"[ОШИБКА]: {e}")

# Вставьте сюда ТОКЕН вашего бота
bot.run("MTU0NDQ0ODEzOTM4ODUyMjU4Nw.G-b5fx.HEupHzHXS8uiIl-5uDe96tfYap-r-aW2IOA1g0")