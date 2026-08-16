from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

phone_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📱 Telefon raqamni yuborish", request_contact=True)]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

def get_main_menu(is_admin: bool = False):
    buttons = [
        [KeyboardButton(text="🏛 Uylar va Loyihalar Katalogi"), KeyboardButton(text="🎁 Bonuslar va Yutuqlar")],
        [KeyboardButton(text="📍 Bizning Lokatsiya"), KeyboardButton(text="📌 Lokatsiyamni Yuborish", request_location=True)],
        [KeyboardButton(text="📊 Mening Profilim"), KeyboardButton(text="📞 Bog'lanish")]
    ]
    if is_admin:
        buttons.append([KeyboardButton(text="⚙️ Admin Paneli")])
        
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)

catalog_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🏡 Shinam Villar (Villas)", callback_data="cat_villas")],
        [InlineKeyboardButton(text="🏢 Hi-Tech Zamonaviy Binolar", callback_data="cat_hitech")],
        [InlineKeyboardButton(text="🏰 Ertaksimon va Ekzotik Uylar", callback_data="cat_fairytale")],
        [InlineKeyboardButton(text="🎨 Interyer va Eksteryer Dizayn", callback_data="cat_design")],
        [InlineKeyboardButton(text="❌ Yopish", callback_data="close_menu")]
    ]
)

admin_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="👥 Barcha Mijozlar Ro'yxati", callback_data="admin_users_list")],
        [InlineKeyboardButton(text="📈 Umumiy Statistika", callback_data="admin_stats")],
        [InlineKeyboardButton(text="❌ Menyuni Yopish", callback_data="close_menu")]
    ]
)

bonuses_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🎰 Kunlik Omadli Bonusingiz", callback_data="spin_wheel")],
        [InlineKeyboardButton(text="❌ Yopish", callback_data="close_menu")]
    ]
)