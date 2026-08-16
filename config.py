import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "8975831182:AAETYJYS75_6U3EJTtiP8Jndt6AgwQZ8-7Y")
ADMIN_IDS = [int(id_str) for id_str in os.getenv("ADMIN_IDS", "7632292521").split(",") if id_str.strip()]