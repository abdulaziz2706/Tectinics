from aiogram import Router, F, Bot
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from config import ADMIN_IDS
from states import RegistrationState
import database as db
import keyboards as kb

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    user_id = message.from_user.id
    is_admin = user_id in ADMIN_IDS
    user_data = db.get_user(user_id)

    if user_data:
        await message.answer(
            f"🏛 **TECTONICS** loyihasiga xush kelibsiz, {user_data[0]}!",
            reply_markup=kb.get_main_menu(is_admin),
            parse_mode="Markdown"
        )
    else:
        await message.answer(
            "🏛 **TECTONICS** platformasiga xush kelibsiz!\n\n"
            "Xizmatlardan foydalanish uchun qisqa ro'yxatdan o'ting.\n"
            "Iltimos, **To'liq ism-sharifingizni** kiriting:"
        )
        await state.set_state(RegistrationState.waiting_for_name)

@router.message(RegistrationState.waiting_for_name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(full_name=message.text)
    await message.answer(
        "Rahmat! Endi pastdagi tugmani bosib **telefon raqamingizni** yuboring:",
        reply_markup=kb.phone_keyboard
    )
    await state.set_state(RegistrationState.waiting_for_phone)

@router.message(RegistrationState.waiting_for_phone, F.contact)
async def process_phone(message: Message, state: FSMContext, bot: Bot):
    user_data = await state.get_data()
    full_name = user_data['full_name']
    phone_number = message.contact.phone_number
    user_id = message.from_user.id
    is_admin = user_id in ADMIN_IDS

    db.add_user(user_id, full_name, phone_number)
    await state.clear()

    await message.answer(
        "✅ **Muvaffaqiyatli ro'yxatdan o'tdingiz!** Sizga 50 bonus ball taqdim etildi.",
        reply_markup=kb.get_main_menu(is_admin),
        parse_mode="Markdown"
    )

    admin_text = (
        f"🚨 **Yangi Foydalanuvchi Ro'yxatdan O'tdi!**\n\n"
        f"👤 **Ismi:** {full_name}\n"
        f"📞 **Tel:** {phone_number}\n"
        f"🆔 **ID:** `{user_id}`\n"
        f"🔗 **Username:** @{message.from_user.username if message.from_user.username else 'Yo-q'}"
    )
    for admin_id in ADMIN_IDS:
        try:
            await bot.send_message(chat_id=admin_id, text=admin_text, parse_mode="Markdown")
        except Exception:
            pass