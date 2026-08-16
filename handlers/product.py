from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
import keyboards as kb

router = Router()

async def safe_delete(message: Message):
    try:
        await message.delete()
    except Exception:
        pass

@router.message(F.text == "🏛 Uylar va Loyihalar Katalogi")
async def show_catalog(message: Message):
    await message.answer("O'zingizga maqbul arxitektura yo'nalishini tanlang:", reply_markup=kb.catalog_inline)

@router.callback_query(F.data.startswith("cat_"))
async def process_catalog_selection(callback: CallbackQuery):
    await safe_delete(callback.message)

    if callback.data == "cat_villas":
        caption = (
            "🏡 **Premium Lux Villar**\n\n"
            "• **Maydoni:** 600 - 1200 m²\n"
            "• **Xususiyati:** Basseyn, Landshaft dizayni, Aqlli uy tizimi\n"
            "• **Narxi:** $250,000 dan boshlanadi\n\n"
            "📞 Buyurtma va konsultatsiya uchun bog'laning."
        )
        photo_url = "https://images.unsplash.com/photo-1613977257363-707ba9348227?w=800"
        await callback.message.answer_photo(photo=photo_url, caption=caption, parse_mode="Markdown")

    elif callback.data == "cat_hitech":
        caption = (
            "🏢 **Hi-Tech Uylar va Binolar**\n\n"
            "• **Maydoni:** 350 - 800 m²\n"
            "• **Xususiyati:** Panoramik oynalar, Minimalizm, Energiya tejamkor uslub\n"
            "• **Narxi:** $180,000 dan boshlanadi\n\n"
            "🛠 Loyiha va Qurilish TECTONICS tomonidan kafolatlanadi."
        )
        photo_url = "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800"
        await callback.message.answer_photo(photo=photo_url, caption=caption, parse_mode="Markdown")

    elif callback.data == "cat_fairytale":
        caption = (
            "🏰 **Ertaksimon va Ekzotik Arxitektura**\n\n"
            "• **Maydoni:** Istalgan hajmda\n"
            "• **Xususiyati:** Eksklyuziv klassik va unikal dizayn, Yevropa qasrlari uslubida\n"
            "• **Narxi:** Loyiha murakkabligiga qarab shakllanadi\n\n"
            "🎨 Rassom va dizaynerlarimiz bilan orzuingizdagi uyni yarating!"
        )
        photo_url = "https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?w=800"
        await callback.message.answer_photo(photo=photo_url, caption=caption, parse_mode="Markdown")

    elif callback.data == "cat_design":
        caption = (
            "🎨 **Eksklyuziv Dizayn va Vizualizatsiya**\n\n"
            "• Interyer 3D loyihasi: **$20 / m²**\n"
            "• Eksteryer va Fasad dizayni: **$15 / m²**\n"
            "• Landshaft loyihasi: **$10 / m²**"
        )
        photo_url = "https://images.unsplash.com/photo-1618221195710-dd6b41faaea6?w=800"
        await callback.message.answer_photo(photo=photo_url, caption=caption, parse_mode="Markdown")

    await callback.answer()

@router.callback_query(F.data == "close_menu")
async def close_menu_callback(callback: CallbackQuery):
    await safe_delete(callback.message)
    await callback.answer("Yopildi")