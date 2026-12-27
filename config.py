import os

BOT_TOKEN = os.environ["BOT_TOKEN"]
C2_HOST = os.environ.get("C2_HOST", "127.0.0.1")
C2_PORT = int(os.environ.get("C2_PORT", "4444"))
# пусто = доступ всем; иначе список Telegram user id через запятую
ALLOWED = {int(x) for x in os.environ.get("ALLOWED_USERS", "").split(",") if x.strip()}