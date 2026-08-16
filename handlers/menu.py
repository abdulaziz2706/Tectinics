from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from config import ADMIN_IDS
import database as db
import keyboards as kb

router = Router()

async def safe_delete(message: Message):
    try:
        await message.delete()
    except Exception:
        pass

@router.message(F.location)
async def handle_user_location(message: Message, bot: Bot):
    user_id = message.from_user.id
    lat = message.location.latitude
    lon = message.location.longitude
    
    db.save_location(user_id, lat, lon)
    user = db.get_user(user_id)
    
    await message.answer("✅ Sizning joylashuvingiz muvaffaqiyatli saqlandi! Tez orada mutaxassisimiz bog'lanadi.")

    admin_loc_text = (
        f"📍 **Foydalanuvchi o'z lokatsiyasini yubordi!**\n\n"
        f"👤 **Ismi:** {user[0] if user else 'Noma-lum'}\n"
        f"📞 **Tel:** {user[1] if user else 'Noma-lum'}\n"
        f"🌐 **Koordinatalar:** `{lat}, {lon}`"
    )
    for admin_id in ADMIN_IDS:
        try:
            await bot.send_message(chat_id=admin_id, text=admin_loc_text, parse_mode="Markdown")
            await bot.send_location(chat_id=admin_id, latitude=lat, longitude=lon)
        except Exception:
            pass

@router.message(F.text == "📊 Mening Profilim")
async def show_stats(message: Message):
    user = db.get_user(message.from_user.id)
    if user:
        msg = (
            f"📊 **TECTONICS Mijoz Profili:**\n\n"
            f"👤 **Ism:** {user[0]}\n"
            f"📞 **Tel:** {user[1]}\n"
            f"💎 **Bonus Ballar:** {user[2]} ball\n"
            f"📍 **Lokatsiya:** {'Biriktirilgan ✅' if user[3] else 'Biriktirilmagan ❌'}"
        )
    else:
        msg = "Siz hali ro'yxatdan o'tmagansiz. /start ni bosing."
    await message.answer(msg, parse_mode="Markdown")

@router.message(F.text == "🎁 Bonuslar va Yutuqlar")
async def show_bonuses(message: Message):
    await message.answer("🎉 **Kunlik Omadli Bonus Dasturi**", reply_markup=kb.bonuses_inline)

@router.callback_query(F.data == "spin_wheel")
async def spin_wheel(callback: CallbackQuery):
    await safe_delete(callback.message)
    await callback.message.answer("🎰 Bugungi bonusingiz: **+20 Ball** hisobingizga qo'shildi! 🥳", parse_mode="Markdown")
    await callback.answer()

@router.message(F.text == "📍 Bizning Lokatsiya")
async def send_our_location(message: Message, bot: Bot):
    await message.answer("🏢 **TECTONICS Bosh Idorasi:** Toshkent sh., Amir Temur shoh ko'chasi, 100-uy.")
    await bot.send_location(chat_id=message.chat.id, latitude=41.311081, longitude=69.240562)

@router.message(F.text == "📞 Bog'lanish")
async def contact_us(message: Message):
    await message.answer(
        "📞 **TECTONICS Aloqa Tizimi:**\n\n"
        "☎️ Telefon: +998 (71) 200-00-00\n"
        "💬 Admin: @tectonics_support\n"
        "🌐 Veb-sayt: www.tectonics.uz"
    )