from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from config import ADMIN_IDS
import database as db
import keyboards as kb

router = Router()

@router.message(F.text == "⚙️ Admin Paneli")
async def show_admin_panel(message: Message):
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("❌ Sizda admin huquqlari mavjud emas.")
        return
    
    await message.answer("🛠 **TECTONICS Boshqaruv Paneli:**", reply_markup=kb.admin_inline, parse_mode="Markdown")

@router.callback_query(F.data == "admin_stats")
async def admin_stats_callback(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        return
    count = db.get_users_count()
    await callback.message.edit_text(f"📈 **Umumiy statistika:**\n\nBazadagi jami mijozlar soni: **{count} ta**", parse_mode="Markdown", reply_markup=kb.admin_inline)

@router.callback_query(F.data == "admin_users_list")
async def admin_users_list_callback(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        return
    users = db.get_all_users()
    if not users:
        await callback.message.edit_text("Bazada hali foydalanuvchilar yo'q.", reply_markup=kb.admin_inline)
        return

    text = "👥 **Mijozlar Ro'yxati:**\n\n"
    for idx, u in enumerate(users, start=1):
        text += f"{idx}. {u[1]} | 📱 {u[2]} | ID: `{u[0]}`\n"
    
    await callback.message.edit_text(text, parse_mode="Markdown", reply_markup=kb.admin_inline)